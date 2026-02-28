/**
 * Math Solver Engine
 * Contains all numerical computation functions referenced by the formula database.
 */

// ─── Helpers ───────────────────────────────────────────────

function round(val, decimals = 4) {
  return Math.round(val * 10 ** decimals) / 10 ** decimals;
}

function factorialRaw(n) {
  if (n < 0) throw new Error("Factorial is not defined for negative numbers");
  if (!Number.isInteger(n)) throw new Error("Factorial requires an integer");
  if (n <= 1) return 1;
  let result = 1;
  for (let i = 2; i <= n; i++) result *= i;
  return result;
}

// ─── Algebra ───────────────────────────────────────────────

function quadratic({ a, b, c }) {
  const discriminant = b * b - 4 * a * c;
  if (discriminant < 0) {
    const realPart = round(-b / (2 * a));
    const imagPart = round(Math.sqrt(-discriminant) / (2 * a));
    return {
      roots: [`${realPart} + ${imagPart}i`, `${realPart} - ${imagPart}i`],
      discriminant,
      nature: "complex",
    };
  }
  const x1 = round((-b + Math.sqrt(discriminant)) / (2 * a));
  const x2 = round((-b - Math.sqrt(discriminant)) / (2 * a));
  return {
    roots: [x1, x2],
    discriminant,
    nature: discriminant === 0 ? "repeated" : "real and distinct",
  };
}

function discriminant({ a, b, c }) {
  const D = b * b - 4 * a * c;
  let nature;
  if (D > 0) nature = "two distinct real roots";
  else if (D === 0) nature = "one repeated real root";
  else nature = "two complex conjugate roots";
  return { discriminant: D, nature };
}

function binomialExpansion({ a, b, n }) {
  const terms = [];
  for (let k = 0; k <= n; k++) {
    const coeff = factorialRaw(n) / (factorialRaw(k) * factorialRaw(n - k));
    const term = coeff * Math.pow(a, n - k) * Math.pow(b, k);
    terms.push({ k, coefficient: coeff, value: round(term) });
  }
  const total = terms.reduce((sum, t) => sum + t.value, 0);
  return { terms, total: round(total) };
}

function differenceOfSquares({ a, b }) {
  return {
    result: a * a - b * b,
    factored: `(${a} + ${b})(${a} - ${b})`,
  };
}

function sumOfCubes({ a, b }) {
  return {
    result: a ** 3 + b ** 3,
    factored: `(${a} + ${b})(${a}² - ${a}·${b} + ${b}²)`,
  };
}

function differenceOfCubes({ a, b }) {
  return {
    result: a ** 3 - b ** 3,
    factored: `(${a} - ${b})(${a}² + ${a}·${b} + ${b}²)`,
  };
}

function arithmeticNth({ a1, d, n }) {
  return { nthTerm: a1 + (n - 1) * d };
}

function arithmeticSum({ a1, d, n }) {
  const sum = (n / 2) * (2 * a1 + (n - 1) * d);
  return { sum };
}

function geometricNth({ a1, r, n }) {
  return { nthTerm: round(a1 * Math.pow(r, n - 1)) };
}

function geometricSum({ a1, r, n }) {
  if (r === 1) return { sum: a1 * n };
  const sum = a1 * (1 - Math.pow(r, n)) / (1 - r);
  return { sum: round(sum) };
}

function geometricInfiniteSum({ a1, r }) {
  if (Math.abs(r) >= 1) throw new Error("|r| must be < 1 for convergence");
  return { sum: round(a1 / (1 - r)) };
}

function logChangeOfBase({ a, b }) {
  return { result: round(Math.log(a) / Math.log(b)) };
}

function absoluteValue({ a }) {
  return { result: Math.abs(a) };
}

// ─── Geometry ──────────────────────────────────────────────

function circleArea({ r }) {
  return { area: round(Math.PI * r * r) };
}

function circleCircumference({ r }) {
  return { circumference: round(2 * Math.PI * r) };
}

function triangleArea({ b, h }) {
  return { area: round(0.5 * b * h) };
}

function herons({ a, b, c }) {
  const s = (a + b + c) / 2;
  const area = Math.sqrt(s * (s - a) * (s - b) * (s - c));
  return { semiPerimeter: s, area: round(area) };
}

function pythagorean({ a, b }) {
  const c = Math.sqrt(a * a + b * b);
  return { hypotenuse: round(c) };
}

function distance2D({ x1, y1, x2, y2 }) {
  const d = Math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2);
  return { distance: round(d) };
}

function midpoint({ x1, y1, x2, y2 }) {
  return { midpoint: [round((x1 + x2) / 2), round((y1 + y2) / 2)] };
}

function slope({ x1, y1, x2, y2 }) {
  if (x2 === x1) return { slope: "undefined (vertical line)" };
  return { slope: round((y2 - y1) / (x2 - x1)) };
}

function sphereVolume({ r }) {
  return { volume: round((4 / 3) * Math.PI * r ** 3) };
}

function sphereSurfaceArea({ r }) {
  return { surfaceArea: round(4 * Math.PI * r ** 2) };
}

function cylinderVolume({ r, h }) {
  return { volume: round(Math.PI * r ** 2 * h) };
}

function coneVolume({ r, h }) {
  return { volume: round((1 / 3) * Math.PI * r ** 2 * h) };
}

function rectangleArea({ l, w }) {
  return { area: l * w };
}

function trapezoidArea({ a, b, h }) {
  return { area: round(0.5 * (a + b) * h) };
}

// ─── Trigonometry ──────────────────────────────────────────

function trigRatios({ theta }) {
  return {
    sin: round(Math.sin(theta)),
    cos: round(Math.cos(theta)),
    tan: round(Math.tan(theta)),
    csc: round(1 / Math.sin(theta)),
    sec: round(1 / Math.cos(theta)),
    cot: round(1 / Math.tan(theta)),
  };
}

function lawOfSines({ a, A, B }) {
  const b = round((a * Math.sin(B)) / Math.sin(A));
  return { b };
}

function lawOfCosines({ a, b, C }) {
  const c = Math.sqrt(a ** 2 + b ** 2 - 2 * a * b * Math.cos(C));
  return { c: round(c) };
}

function doubleAngleSin({ theta }) {
  return { result: round(2 * Math.sin(theta) * Math.cos(theta)) };
}

function doubleAngleCos({ theta }) {
  return { result: round(Math.cos(theta) ** 2 - Math.sin(theta) ** 2) };
}

function radiansToDegrees({ radians, degrees }) {
  if (radians !== undefined) return { degrees: round(radians * (180 / Math.PI)) };
  if (degrees !== undefined) return { radians: round(degrees * (Math.PI / 180)) };
  throw new Error("Provide either 'radians' or 'degrees'");
}

// ─── Calculus ──────────────────────────────────────────────

function powerRuleDerivative({ n, x }) {
  const coefficient = n;
  const newExponent = n - 1;
  const value = coefficient * Math.pow(x, newExponent);
  return {
    derivative: `${coefficient}x^${newExponent}`,
    valueAtX: round(value),
  };
}

// ─── Statistics ────────────────────────────────────────────

function mean({ values }) {
  const sum = values.reduce((a, b) => a + b, 0);
  return { mean: round(sum / values.length) };
}

function median({ values }) {
  const sorted = [...values].sort((a, b) => a - b);
  const mid = Math.floor(sorted.length / 2);
  const result =
    sorted.length % 2 === 0
      ? (sorted[mid - 1] + sorted[mid]) / 2
      : sorted[mid];
  return { median: result };
}

function mode({ values }) {
  const freq = {};
  values.forEach((v) => (freq[v] = (freq[v] || 0) + 1));
  const maxFreq = Math.max(...Object.values(freq));
  const modes = Object.keys(freq)
    .filter((k) => freq[k] === maxFreq)
    .map(Number);
  return { mode: modes, frequency: maxFreq };
}

function variance({ values }) {
  const m = values.reduce((a, b) => a + b, 0) / values.length;
  const v = values.reduce((sum, x) => sum + (x - m) ** 2, 0) / values.length;
  return { variance: round(v), mean: round(m) };
}

function standardDeviation({ values }) {
  const m = values.reduce((a, b) => a + b, 0) / values.length;
  const v = values.reduce((sum, x) => sum + (x - m) ** 2, 0) / values.length;
  return { standardDeviation: round(Math.sqrt(v)), variance: round(v), mean: round(m) };
}

function zScore({ x, mu, sigma }) {
  return { zScore: round((x - mu) / sigma) };
}

function pearsonCorrelation({ xValues, yValues }) {
  const n = xValues.length;
  if (n !== yValues.length) throw new Error("Arrays must have same length");
  const mx = xValues.reduce((a, b) => a + b, 0) / n;
  const my = yValues.reduce((a, b) => a + b, 0) / n;
  let num = 0, dx = 0, dy = 0;
  for (let i = 0; i < n; i++) {
    const xi = xValues[i] - mx;
    const yi = yValues[i] - my;
    num += xi * yi;
    dx += xi * xi;
    dy += yi * yi;
  }
  const r = num / Math.sqrt(dx * dy);
  return { r: round(r) };
}

function linearRegression({ xValues, yValues }) {
  const n = xValues.length;
  const sx = xValues.reduce((a, b) => a + b, 0);
  const sy = yValues.reduce((a, b) => a + b, 0);
  const sxy = xValues.reduce((s, x, i) => s + x * yValues[i], 0);
  const sx2 = xValues.reduce((s, x) => s + x * x, 0);
  const m = (n * sxy - sx * sy) / (n * sx2 - sx * sx);
  const b = (sy - m * sx) / n;
  return { slope: round(m), intercept: round(b), equation: `y = ${round(m)}x + ${round(b)}` };
}

// ─── Combinatorics ─────────────────────────────────────────

function permutation({ n, r }) {
  return { result: factorialRaw(n) / factorialRaw(n - r) };
}

function combination({ n, r }) {
  return { result: factorialRaw(n) / (factorialRaw(r) * factorialRaw(n - r)) };
}

function factorial({ n }) {
  return { result: factorialRaw(n) };
}

// ─── Probability ───────────────────────────────────────────

function basicProbability({ favorable, total }) {
  return { probability: round(favorable / total) };
}

function bayesTheorem({ pA, pBgivenA, pB }) {
  return { posteriorProbability: round((pBgivenA * pA) / pB) };
}

function expectedValue({ values, probabilities }) {
  const ev = values.reduce((s, v, i) => s + v * probabilities[i], 0);
  return { expectedValue: round(ev) };
}

function binomialProbability({ n, k, p }) {
  const coeff = factorialRaw(n) / (factorialRaw(k) * factorialRaw(n - k));
  const prob = coeff * Math.pow(p, k) * Math.pow(1 - p, n - k);
  return { probability: round(prob) };
}

function normalPDF({ x, mu, sigma }) {
  const coeff = 1 / (sigma * Math.sqrt(2 * Math.PI));
  const exp = -((x - mu) ** 2) / (2 * sigma ** 2);
  return { pdf: round(coeff * Math.E ** exp) };
}

// ─── Linear Algebra ────────────────────────────────────────

function dotProduct({ a, b }) {
  if (a.length !== b.length) throw new Error("Vectors must have same dimension");
  const result = a.reduce((s, v, i) => s + v * b[i], 0);
  return { dotProduct: result };
}

function crossProduct({ a, b }) {
  if (a.length !== 3 || b.length !== 3) throw new Error("Cross product requires 3D vectors");
  return {
    crossProduct: [
      a[1] * b[2] - a[2] * b[1],
      a[2] * b[0] - a[0] * b[2],
      a[0] * b[1] - a[1] * b[0],
    ],
  };
}

function determinant2x2({ a, b, c, d }) {
  return { determinant: a * d - b * c };
}

function determinant3x3({ matrix }) {
  const [[a, b, c], [d, e, f], [g, h, i]] = matrix;
  const det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g);
  return { determinant: det };
}

function vectorMagnitude({ v }) {
  const mag = Math.sqrt(v.reduce((s, x) => s + x * x, 0));
  return { magnitude: round(mag) };
}

// ─── Number Theory ─────────────────────────────────────────

function gcd({ a, b }) {
  a = Math.abs(a);
  b = Math.abs(b);
  while (b) {
    [a, b] = [b, a % b];
  }
  return { gcd: a };
}

function lcm({ a, b }) {
  const g = gcd({ a, b }).gcd;
  return { lcm: Math.abs(a * b) / g };
}

function modExp({ base, exp, m }) {
  let result = 1;
  base = base % m;
  while (exp > 0) {
    if (exp % 2 === 1) result = (result * base) % m;
    exp = Math.floor(exp / 2);
    base = (base * base) % m;
  }
  return { result };
}

// ─── Financial ─────────────────────────────────────────────

function compoundInterest({ P, r, n, t }) {
  const A = P * Math.pow(1 + r / n, n * t);
  return { futureValue: round(A, 2), interestEarned: round(A - P, 2) };
}

function simpleInterest({ P, r, t }) {
  const interest = P * r * t;
  return { totalAmount: round(P + interest, 2), interestEarned: round(interest, 2) };
}

function presentValue({ FV, r, t }) {
  const PV = FV / Math.pow(1 + r, t);
  return { presentValue: round(PV, 2) };
}

// ─── Physics-Math ──────────────────────────────────────────

function speedDistanceTime({ v, t, d }) {
  if (v !== undefined && t !== undefined) return { distance: round(v * t) };
  if (d !== undefined && t !== undefined) return { speed: round(d / t) };
  if (d !== undefined && v !== undefined) return { time: round(d / v) };
  throw new Error("Provide any two of: v (speed), t (time), d (distance)");
}

function kinematics({ u, v, a, t, s }) {
  const results = {};
  if (u !== undefined && a !== undefined && t !== undefined) {
    results.v = round(u + a * t);
    results.s = round(u * t + 0.5 * a * t * t);
  } else if (u !== undefined && v !== undefined && t !== undefined) {
    results.a = round((v - u) / t);
    results.s = round((u + v) * t / 2);
  } else if (u !== undefined && a !== undefined && s !== undefined) {
    results.v = round(Math.sqrt(u * u + 2 * a * s));
    results.t = round((results.v - u) / a);
  } else {
    throw new Error("Provide at least 3 of: u, v, a, t, s");
  }
  return results;
}

function newtonsSecondLaw({ m, a }) {
  return { force: round(m * a) };
}

function workEnergy({ F, d, theta = 0 }) {
  return { work: round(F * d * Math.cos(theta)) };
}

function kineticEnergy({ m, v }) {
  return { kineticEnergy: round(0.5 * m * v * v) };
}

function potentialEnergy({ m, g = 9.8, h }) {
  return { potentialEnergy: round(m * g * h) };
}

// ─── Export all solvers ────────────────────────────────────

export const solvers = {
  quadratic,
  discriminant,
  binomialExpansion,
  differenceOfSquares,
  sumOfCubes,
  differenceOfCubes,
  arithmeticNth,
  arithmeticSum,
  geometricNth,
  geometricSum,
  geometricInfiniteSum,
  logChangeOfBase,
  absoluteValue,
  circleArea,
  circleCircumference,
  triangleArea,
  herons,
  pythagorean,
  distance2D,
  midpoint,
  slope,
  sphereVolume,
  sphereSurfaceArea,
  cylinderVolume,
  coneVolume,
  rectangleArea,
  trapezoidArea,
  trigRatios,
  lawOfSines,
  lawOfCosines,
  doubleAngleSin,
  doubleAngleCos,
  radiansToDegrees,
  powerRuleDerivative,
  mean,
  median,
  mode,
  variance,
  standardDeviation,
  zScore,
  pearsonCorrelation,
  linearRegression,
  permutation,
  combination,
  factorial,
  basicProbability,
  bayesTheorem,
  expectedValue,
  binomialProbability,
  normalPDF,
  dotProduct,
  crossProduct,
  determinant2x2,
  determinant3x3,
  vectorMagnitude,
  gcd,
  lcm,
  modExp,
  compoundInterest,
  simpleInterest,
  presentValue,
  speedDistanceTime,
  kinematics,
  newtonsSecondLaw,
  workEnergy,
  kineticEnergy,
  potentialEnergy,
};
