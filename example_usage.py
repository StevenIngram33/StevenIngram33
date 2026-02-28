#!/usr/bin/env python3
"""
Example usage of the Math Agent
Demonstrates various ways to interact with the formula database
"""

from math_agent import MathAgent


def example_search_and_retrieve():
    """Example: Searching and retrieving formulas"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Search and Retrieve Formulas")
    print("="*70)
    
    agent = MathAgent()
    
    # Search for formulas related to "area"
    print("\n🔍 Searching for formulas containing 'area'...")
    results = agent.search_formulas("area")
    print(f"Found {len(results)} formulas:")
    for formula in results:
        print(f"  • {formula.name} ({formula.category})")
    
    # Get a specific formula
    print("\n📐 Getting Pythagorean Theorem...")
    formula = agent.get_formula("geometry", "pythagorean_theorem")
    if formula:
        print(agent.display_formula(formula))


def example_computations():
    """Example: Using built-in computation methods"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Mathematical Computations")
    print("="*70)
    
    agent = MathAgent()
    
    # Solve quadratic equation
    print("\n1️⃣ Solving quadratic equation: 2x² + 3x - 2 = 0")
    x1, x2 = agent.quadratic_solve(2, 3, -2)
    print(f"   Solutions: x₁ = {x1:.3f}, x₂ = {x2:.3f}")
    
    # Complex roots
    print("\n2️⃣ Solving quadratic with complex roots: x² + 2x + 5 = 0")
    x1, x2 = agent.quadratic_solve(1, 2, 5)
    print(f"   Solutions: x₁ = {x1}, x₂ = {x2}")
    
    # Geometry calculations
    print("\n3️⃣ Geometry calculations:")
    print(f"   Circle (r=7): Area = {agent.circle_area(7):.2f}, Circumference = {agent.circle_circumference(7):.2f}")
    print(f"   Sphere (r=5): Volume = {agent.sphere_volume(5):.2f}, Surface Area = {agent.sphere_surface_area(5):.2f}")
    print(f"   Triangle (base=10, height=6): Area = {agent.triangle_area(10, 6):.2f}")
    
    # Pythagorean theorem
    print("\n4️⃣ Right triangle with legs a=5, b=12:")
    c = agent.pythagorean(5, 12)
    print(f"   Hypotenuse c = {c}")
    
    # Heron's formula
    print("\n5️⃣ Triangle with sides 3, 4, 5:")
    area = agent.heron_formula(3, 4, 5)
    print(f"   Area (Heron's formula) = {area:.2f}")


def example_statistics():
    """Example: Statistical calculations"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Statistical Analysis")
    print("="*70)
    
    agent = MathAgent()
    
    data = [12, 15, 18, 20, 22, 25, 28, 30, 32, 35]
    
    print(f"\n📊 Dataset: {data}")
    print(f"   Mean: {agent.mean(data):.2f}")
    print(f"   Variance: {agent.variance(data):.2f}")
    print(f"   Standard Deviation: {agent.standard_deviation(data):.2f}")
    
    # Z-score
    value = 30
    mu = agent.mean(data)
    sigma = agent.standard_deviation(data)
    z = agent.z_score(value, mu, sigma)
    print(f"\n   Z-score for value {value}: {z:.3f}")
    print(f"   (This value is {abs(z):.2f} standard deviations {'above' if z > 0 else 'below'} the mean)")


def example_combinatorics():
    """Example: Combinatorics calculations"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Combinatorics")
    print("="*70)
    
    agent = MathAgent()
    
    print("\n🎲 Combinatorics examples:")
    
    # Combinations
    print(f"\n   C(10, 3) - Choose 3 items from 10: {agent.combination(10, 3)}")
    print(f"   C(52, 5) - 5-card poker hands: {agent.combination(52, 5):,}")
    
    # Permutations
    print(f"\n   P(10, 3) - Arrange 3 items from 10: {agent.permutation(10, 3)}")
    print(f"   P(26, 3) - 3-letter arrangements: {agent.permutation(26, 3):,}")
    
    # Factorial
    print(f"\n   10! = {agent.factorial(10):,}")


def example_physics():
    """Example: Physics calculations"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Physics Formulas")
    print("="*70)
    
    agent = MathAgent()
    
    print("\n⚡ Physics calculations:")
    
    # Kinetic energy
    mass = 5  # kg
    velocity = 20  # m/s
    ke = agent.kinetic_energy(mass, velocity)
    print(f"\n   Kinetic Energy (m={mass}kg, v={velocity}m/s): {ke} J")
    
    # Potential energy
    height = 10  # m
    pe = agent.potential_energy(mass, height)
    print(f"   Potential Energy (m={mass}kg, h={height}m): {pe:.2f} J")
    
    # Ohm's law
    print(f"\n   Ohm's Law:")
    print(f"   Given V=12V, I=2A → R = {agent.ohms_law(V=12, I=2)} Ω")
    print(f"   Given V=9V, R=3Ω → I = {agent.ohms_law(V=9, R=3)} A")
    print(f"   Given I=5A, R=4Ω → V = {agent.ohms_law(I=5, R=4)} V")


def example_browse_categories():
    """Example: Browse formulas by category"""
    print("\n" + "="*70)
    print("EXAMPLE 6: Browse by Category")
    print("="*70)
    
    agent = MathAgent()
    
    # List all categories
    print("\n📚 All categories:")
    for category in agent.list_categories():
        count = len(agent.formulas[category])
        print(f"   • {category.replace('_', ' ').title()}: {count} formulas")
    
    # Display calculus category
    print(agent.display_category("calculus"))


def example_series_calculations():
    """Example: Series calculations"""
    print("\n" + "="*70)
    print("EXAMPLE 7: Series Calculations")
    print("="*70)
    
    agent = MathAgent()
    
    # Arithmetic series
    print("\n➕ Arithmetic Series: 2, 5, 8, 11, ... (first 10 terms)")
    a1 = 2
    d = 3
    n = 10
    sum_arith = agent.arithmetic_series_sum(a1, n, d)
    print(f"   Sum = {sum_arith}")
    
    # Geometric series
    print("\n✖️ Geometric Series: 3, 6, 12, 24, ... (first 8 terms)")
    a1 = 3
    r = 2
    n = 8
    sum_geom = agent.geometric_series_sum(a1, r, n)
    print(f"   Sum = {sum_geom}")


def example_trigonometry():
    """Example: Trigonometry formulas"""
    print("\n" + "="*70)
    print("EXAMPLE 8: Trigonometry")
    print("="*70)
    
    agent = MathAgent()
    
    # Display all trig formulas
    print(agent.display_category("trigonometry"))
    
    # Law of cosines calculation
    print("\n📐 Law of Cosines Example:")
    print("   Triangle with sides a=5, b=7, angle C=60°")
    c = agent.law_of_cosines(5, 7, 60)
    print(f"   Side c = {c:.3f}")


def main():
    """Run all examples"""
    print("\n" + "="*70)
    print("🤖 MATH AGENT - COMPREHENSIVE EXAMPLES")
    print("="*70)
    
    example_search_and_retrieve()
    example_computations()
    example_statistics()
    example_combinatorics()
    example_physics()
    example_browse_categories()
    example_series_calculations()
    example_trigonometry()
    
    print("\n" + "="*70)
    print("✅ All examples completed!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
