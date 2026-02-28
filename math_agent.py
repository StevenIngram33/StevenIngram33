#!/usr/bin/env python3
"""
Math Agent - An intelligent agent for mathematical formulas and computations
Provides access to a comprehensive database of mathematical formulas across multiple domains
"""

import json
import math
import re
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass


@dataclass
class Formula:
    """Represents a mathematical formula"""
    name: str
    formula: str
    description: str
    variables: Dict[str, str]
    category: str
    key: str
    example: Optional[str] = None


class MathAgent:
    """
    An intelligent math agent that provides access to mathematical formulas
    and can perform computations using them.
    """
    
    def __init__(self, db_path: str = "math_formulas_db.json"):
        """Initialize the math agent with formula database"""
        self.db_path = db_path
        self.formulas: Dict[str, Dict[str, Formula]] = {}
        self.load_database()
    
    def load_database(self) -> None:
        """Load the formula database from JSON file"""
        try:
            with open(self.db_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            for category, formulas in data.items():
                self.formulas[category] = {}
                for key, formula_data in formulas.items():
                    self.formulas[category][key] = Formula(
                        name=formula_data['name'],
                        formula=formula_data['formula'],
                        description=formula_data['description'],
                        variables=formula_data['variables'],
                        category=category,
                        key=key,
                        example=formula_data.get('example')
                    )
            
            print(f"✓ Loaded {self.count_formulas()} formulas from {len(self.formulas)} categories")
        
        except FileNotFoundError:
            print(f"Error: Database file '{self.db_path}' not found")
            raise
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in database file: {e}")
            raise
    
    def count_formulas(self) -> int:
        """Count total number of formulas in database"""
        return sum(len(formulas) for formulas in self.formulas.values())
    
    def list_categories(self) -> List[str]:
        """Get list of all formula categories"""
        return list(self.formulas.keys())
    
    def get_category(self, category: str) -> Optional[Dict[str, Formula]]:
        """Get all formulas in a specific category"""
        return self.formulas.get(category)
    
    def get_formula(self, category: str, key: str) -> Optional[Formula]:
        """Get a specific formula by category and key"""
        if category in self.formulas:
            return self.formulas[category].get(key)
        return None
    
    def search_formulas(self, query: str) -> List[Formula]:
        """
        Search for formulas by name, description, or category
        Returns list of matching formulas
        """
        query_lower = query.lower()
        results = []
        
        for category, formulas in self.formulas.items():
            for formula in formulas.values():
                if (query_lower in formula.name.lower() or
                    query_lower in formula.description.lower() or
                    query_lower in category.lower() or
                    query_lower in formula.key.lower()):
                    results.append(formula)
        
        return results
    
    def display_formula(self, formula: Formula, detailed: bool = True) -> str:
        """Format formula for display"""
        output = []
        output.append(f"\n{'='*70}")
        output.append(f"📐 {formula.name}")
        output.append(f"{'='*70}")
        output.append(f"Category: {formula.category.replace('_', ' ').title()}")
        output.append(f"\nFormula: {formula.formula}")
        output.append(f"\nDescription: {formula.description}")
        
        if detailed and formula.variables:
            output.append("\nVariables:")
            for var, desc in formula.variables.items():
                output.append(f"  • {var}: {desc}")
        
        if formula.example:
            output.append(f"\nExample: {formula.example}")
        
        output.append('='*70)
        return '\n'.join(output)
    
    def display_category(self, category: str) -> str:
        """Display all formulas in a category"""
        if category not in self.formulas:
            return f"Category '{category}' not found"
        
        output = []
        output.append(f"\n{'='*70}")
        output.append(f"📚 {category.replace('_', ' ').upper()} FORMULAS")
        output.append(f"{'='*70}\n")
        
        for key, formula in self.formulas[category].items():
            output.append(f"• {formula.name}")
            output.append(f"  {formula.formula}")
            output.append(f"  → {formula.description}\n")
        
        return '\n'.join(output)
    
    def list_all_formulas(self, brief: bool = True) -> str:
        """List all formulas in the database"""
        output = []
        output.append(f"\n{'='*70}")
        output.append(f"📖 MATH FORMULA DATABASE")
        output.append(f"{'='*70}")
        output.append(f"Total: {self.count_formulas()} formulas in {len(self.formulas)} categories\n")
        
        for category in sorted(self.formulas.keys()):
            output.append(f"\n{category.replace('_', ' ').upper()} ({len(self.formulas[category])} formulas):")
            for formula in self.formulas[category].values():
                if brief:
                    output.append(f"  • {formula.name}")
                else:
                    output.append(f"  • {formula.name}: {formula.formula}")
        
        output.append(f"\n{'='*70}")
        return '\n'.join(output)
    
    # Mathematical computation methods
    
    def quadratic_solve(self, a: float, b: float, c: float) -> Tuple[Optional[complex], Optional[complex]]:
        """
        Solve quadratic equation ax² + bx + c = 0
        Returns tuple of two solutions (may be complex)
        """
        discriminant = b**2 - 4*a*c
        
        if discriminant >= 0:
            x1 = (-b + math.sqrt(discriminant)) / (2*a)
            x2 = (-b - math.sqrt(discriminant)) / (2*a)
            return (x1, x2)
        else:
            real_part = -b / (2*a)
            imag_part = math.sqrt(abs(discriminant)) / (2*a)
            x1 = complex(real_part, imag_part)
            x2 = complex(real_part, -imag_part)
            return (x1, x2)
    
    def arithmetic_series_sum(self, a1: float, n: int, d: float) -> float:
        """Calculate sum of arithmetic series"""
        return n/2 * (2*a1 + (n-1)*d)
    
    def geometric_series_sum(self, a1: float, r: float, n: int) -> float:
        """Calculate sum of geometric series"""
        if r == 1:
            return a1 * n
        return a1 * (1 - r**n) / (1 - r)
    
    def pythagorean(self, a: Optional[float] = None, b: Optional[float] = None, 
                    c: Optional[float] = None) -> float:
        """
        Solve Pythagorean theorem a² + b² = c²
        Provide any two values to find the third
        """
        if a is not None and b is not None:
            return math.sqrt(a**2 + b**2)
        elif a is not None and c is not None:
            return math.sqrt(c**2 - a**2)
        elif b is not None and c is not None:
            return math.sqrt(c**2 - b**2)
        else:
            raise ValueError("Must provide exactly two values")
    
    def circle_area(self, radius: float) -> float:
        """Calculate area of circle"""
        return math.pi * radius**2
    
    def circle_circumference(self, radius: float) -> float:
        """Calculate circumference of circle"""
        return 2 * math.pi * radius
    
    def sphere_volume(self, radius: float) -> float:
        """Calculate volume of sphere"""
        return (4/3) * math.pi * radius**3
    
    def sphere_surface_area(self, radius: float) -> float:
        """Calculate surface area of sphere"""
        return 4 * math.pi * radius**2
    
    def triangle_area(self, base: float, height: float) -> float:
        """Calculate area of triangle"""
        return 0.5 * base * height
    
    def heron_formula(self, a: float, b: float, c: float) -> float:
        """Calculate triangle area using Heron's formula"""
        s = (a + b + c) / 2
        return math.sqrt(s * (s-a) * (s-b) * (s-c))
    
    def mean(self, values: List[float]) -> float:
        """Calculate arithmetic mean"""
        return sum(values) / len(values)
    
    def variance(self, values: List[float]) -> float:
        """Calculate variance"""
        mu = self.mean(values)
        return sum((x - mu)**2 for x in values) / len(values)
    
    def standard_deviation(self, values: List[float]) -> float:
        """Calculate standard deviation"""
        return math.sqrt(self.variance(values))
    
    def z_score(self, x: float, mu: float, sigma: float) -> float:
        """Calculate z-score"""
        return (x - mu) / sigma
    
    def factorial(self, n: int) -> int:
        """Calculate factorial"""
        return math.factorial(n)
    
    def combination(self, n: int, r: int) -> int:
        """Calculate combination C(n,r)"""
        return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))
    
    def permutation(self, n: int, r: int) -> int:
        """Calculate permutation P(n,r)"""
        return math.factorial(n) // math.factorial(n - r)
    
    def law_of_cosines(self, a: float, b: float, C_degrees: float) -> float:
        """Calculate side c using law of cosines"""
        C_rad = math.radians(C_degrees)
        return math.sqrt(a**2 + b**2 - 2*a*b*math.cos(C_rad))
    
    def kinetic_energy(self, mass: float, velocity: float) -> float:
        """Calculate kinetic energy"""
        return 0.5 * mass * velocity**2
    
    def potential_energy(self, mass: float, height: float, g: float = 9.81) -> float:
        """Calculate gravitational potential energy"""
        return mass * g * height
    
    def ohms_law(self, V: Optional[float] = None, I: Optional[float] = None, 
                 R: Optional[float] = None) -> float:
        """
        Apply Ohm's law V = IR
        Provide any two values to find the third
        """
        if V is not None and I is not None:
            return V / I  # Returns R
        elif V is not None and R is not None:
            return V / R  # Returns I
        elif I is not None and R is not None:
            return I * R  # Returns V
        else:
            raise ValueError("Must provide exactly two values")


def main():
    """Demo of the Math Agent"""
    agent = MathAgent()
    
    print("\n🤖 MATH AGENT - Your Mathematical Formula Assistant")
    print("="*70)
    
    # List all categories
    print("\n📚 Available Categories:")
    for i, category in enumerate(agent.list_categories(), 1):
        count = len(agent.formulas[category])
        print(f"  {i}. {category.replace('_', ' ').title()} ({count} formulas)")
    
    # Search example
    print("\n\n🔍 Search Example: 'quadratic'")
    results = agent.search_formulas("quadratic")
    for formula in results:
        print(agent.display_formula(formula, detailed=False))
    
    # Computation examples
    print("\n\n🧮 COMPUTATION EXAMPLES")
    print("="*70)
    
    print("\n1. Quadratic Equation: x² - 5x + 6 = 0")
    x1, x2 = agent.quadratic_solve(1, -5, 6)
    print(f"   Solutions: x₁ = {x1}, x₂ = {x2}")
    
    print("\n2. Pythagorean Theorem: a=3, b=4, c=?")
    c = agent.pythagorean(3, 4)
    print(f"   Hypotenuse: c = {c}")
    
    print("\n3. Circle with radius 5")
    print(f"   Area: {agent.circle_area(5):.2f}")
    print(f"   Circumference: {agent.circle_circumference(5):.2f}")
    
    print("\n4. Statistics: [2, 4, 6, 8, 10]")
    data = [2, 4, 6, 8, 10]
    print(f"   Mean: {agent.mean(data)}")
    print(f"   Std Dev: {agent.standard_deviation(data):.2f}")
    
    print("\n5. Combinations: C(10, 3)")
    print(f"   Result: {agent.combination(10, 3)}")
    
    print("\n6. Kinetic Energy: mass=2kg, velocity=10m/s")
    print(f"   KE = {agent.kinetic_energy(2, 10)} J")
    
    # Display a category
    print("\n\n" + agent.display_category("trigonometry"))
    
    print("\n✓ Math Agent Demo Complete!")


if __name__ == "__main__":
    main()
