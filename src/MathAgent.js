import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { solvers } from "./solvers.js";

const __dirname = dirname(fileURLToPath(import.meta.url));

export class MathAgent {
  #formulas;
  #index; // inverted index: tag -> formula ids

  constructor() {
    const raw = readFileSync(join(__dirname, "db", "formulas.json"), "utf-8");
    const db = JSON.parse(raw);
    this.#formulas = new Map(db.formulas.map((f) => [f.id, f]));
    this.#index = this.#buildIndex(db.formulas);
    this.categories = db.categories;
  }

  // ─── Index builder ─────────────────────────────────────

  #buildIndex(formulas) {
    const idx = new Map();
    for (const f of formulas) {
      const tokens = new Set([
        ...f.tags,
        ...f.name.toLowerCase().split(/\s+/),
        f.category,
      ]);
      for (const token of tokens) {
        if (!idx.has(token)) idx.set(token, new Set());
        idx.get(token).add(f.id);
      }
    }
    return idx;
  }

  // ─── Core queries ──────────────────────────────────────

  /** Get a formula by its exact ID */
  get(id) {
    return this.#formulas.get(id) ?? null;
  }

  /** List all formulas, optionally filtered by category */
  list(category) {
    const all = [...this.#formulas.values()];
    if (!category) return all;
    return all.filter((f) => f.category === category);
  }

  /** Full-text search across name, tags, category, and description */
  search(query) {
    const terms = query
      .toLowerCase()
      .split(/\s+/)
      .filter(Boolean);

    // Score each formula by how many query terms it matches
    const scores = new Map();

    for (const term of terms) {
      // Exact index hits
      for (const [key, ids] of this.#index) {
        if (key.includes(term)) {
          for (const id of ids) {
            scores.set(id, (scores.get(id) || 0) + (key === term ? 3 : 1));
          }
        }
      }

      // Description substring match
      for (const [id, f] of this.#formulas) {
        if (f.description.toLowerCase().includes(term)) {
          scores.set(id, (scores.get(id) || 0) + 1);
        }
        if (f.formula.toLowerCase().includes(term)) {
          scores.set(id, (scores.get(id) || 0) + 2);
        }
      }
    }

    return [...scores.entries()]
      .sort((a, b) => b[1] - a[1])
      .map(([id, score]) => ({ ...this.#formulas.get(id), _score: score }));
  }

  // ─── Solve ─────────────────────────────────────────────

  /** Solve a formula by ID with given variable values */
  solve(formulaId, variables) {
    const formula = this.#formulas.get(formulaId);
    if (!formula) throw new Error(`Formula not found: ${formulaId}`);
    if (!formula.solvable) {
      throw new Error(
        `Formula "${formula.name}" is a reference formula and cannot be computed directly.`
      );
    }
    const fn = solvers[formula.solverFn];
    if (!fn) throw new Error(`Solver not implemented: ${formula.solverFn}`);
    return {
      formula: formula.name,
      expression: formula.formula,
      input: variables,
      result: fn(variables),
    };
  }

  // ─── Smart query (natural-language-ish) ────────────────

  /**
   * Accepts a natural language query and tries to:
   * 1) Find the best matching formula
   * 2) If variables are supplied, compute the result
   */
  query(text, variables) {
    const results = this.search(text);
    if (results.length === 0) {
      return { match: null, message: "No matching formulas found." };
    }
    const best = results[0];
    const response = {
      match: best,
      alternatives: results.slice(1, 5),
    };
    if (variables && best.solvable) {
      try {
        response.solution = this.solve(best.id, variables);
      } catch (e) {
        response.solveError = e.message;
      }
    }
    return response;
  }

  // ─── Evaluate arbitrary math expression (safe) ─────────

  evaluate(expression) {
    // Allow only safe characters: digits, operators, parens, dots, spaces, and Math functions
    const sanitized = expression.replace(/\s+/g, "");
    const allowed = /^[0-9+\-*/().,%^a-zA-Z_]+$/;
    if (!allowed.test(sanitized)) {
      throw new Error("Expression contains invalid characters");
    }

    // Replace common math notation
    let expr = expression
      .replace(/\^/g, "**")
      .replace(/\bsqrt\b/g, "Math.sqrt")
      .replace(/\babs\b/g, "Math.abs")
      .replace(/\bsin\b/g, "Math.sin")
      .replace(/\bcos\b/g, "Math.cos")
      .replace(/\btan\b/g, "Math.tan")
      .replace(/\blog\b/g, "Math.log10")
      .replace(/\bln\b/g, "Math.log")
      .replace(/\bpi\b/gi, "Math.PI")
      .replace(/\be\b/g, "Math.E")
      .replace(/\bfloor\b/g, "Math.floor")
      .replace(/\bceil\b/g, "Math.ceil")
      .replace(/\bround\b/g, "Math.round")
      .replace(/\bmin\b/g, "Math.min")
      .replace(/\bmax\b/g, "Math.max")
      .replace(/\bpow\b/g, "Math.pow");

    // Block anything that looks like a function call that isn't Math.*
    const dangerousPattern = /(?<!Math\.)\b[a-zA-Z_]\w*\s*\(/;
    if (dangerousPattern.test(expr.replace(/Math\.\w+/g, ""))) {
      throw new Error("Expression contains disallowed function calls");
    }

    try {
      const fn = new Function(`"use strict"; return (${expr});`);
      const result = fn();
      if (typeof result !== "number" || !isFinite(result)) {
        throw new Error("Result is not a finite number");
      }
      return {
        expression,
        result: Math.round(result * 1e10) / 1e10,
      };
    } catch (e) {
      throw new Error(`Evaluation failed: ${e.message}`);
    }
  }

  // ─── Stats / info ──────────────────────────────────────

  get stats() {
    const byCategory = {};
    for (const f of this.#formulas.values()) {
      byCategory[f.category] = (byCategory[f.category] || 0) + 1;
    }
    return {
      totalFormulas: this.#formulas.size,
      categories: this.categories.length,
      byCategory,
    };
  }
}
