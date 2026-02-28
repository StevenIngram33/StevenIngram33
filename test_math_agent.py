#!/usr/bin/env python3
"""
Test suite for Math Agent
Run with: python3 test_math_agent.py
"""

import sys
from math_agent import MathAgent


class TestRunner:
    """Simple test runner"""
    
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.tests = []
    
    def assert_equal(self, actual, expected, test_name):
        """Assert two values are equal"""
        if actual == expected:
            self.passed += 1
            print(f"✓ {test_name}")
            return True
        else:
            self.failed += 1
            print(f"✗ {test_name}")
            print(f"  Expected: {expected}")
            print(f"  Got: {actual}")
            return False
    
    def assert_almost_equal(self, actual, expected, test_name, tolerance=0.01):
        """Assert two floats are almost equal"""
        if abs(actual - expected) < tolerance:
            self.passed += 1
            print(f"✓ {test_name}")
            return True
        else:
            self.failed += 1
            print(f"✗ {test_name}")
            print(f"  Expected: {expected}")
            print(f"  Got: {actual}")
            return False
    
    def assert_true(self, condition, test_name):
        """Assert condition is true"""
        if condition:
            self.passed += 1
            print(f"✓ {test_name}")
            return True
        else:
            self.failed += 1
            print(f"✗ {test_name}")
            return False
    
    def summary(self):
        """Print test summary"""
        total = self.passed + self.failed
        print("\n" + "="*70)
        print(f"TEST SUMMARY: {self.passed}/{total} passed")
        if self.failed == 0:
            print("✅ All tests passed!")
        else:
            print(f"❌ {self.failed} test(s) failed")
        print("="*70)
        return self.failed == 0


def test_database_loading(agent, test):
    """Test database loading"""
    print("\n📚 Testing Database Loading...")
    
    test.assert_true(
        agent.count_formulas() > 0,
        "Database loaded with formulas"
    )
    
    test.assert_true(
        len(agent.list_categories()) > 0,
        "Categories loaded"
    )
    
    test.assert_true(
        "algebra" in agent.list_categories(),
        "Algebra category exists"
    )


def test_formula_retrieval(agent, test):
    """Test formula retrieval"""
    print("\n🔍 Testing Formula Retrieval...")
    
    # Get category
    geometry = agent.get_category("geometry")
    test.assert_true(
        geometry is not None,
        "Get geometry category"
    )
    
    # Get specific formula
    formula = agent.get_formula("geometry", "pythagorean_theorem")
    test.assert_true(
        formula is not None,
        "Get Pythagorean theorem"
    )
    
    test.assert_equal(
        formula.formula,
        "a² + b² = c²",
        "Pythagorean formula correct"
    )


def test_search(agent, test):
    """Test search functionality"""
    print("\n🔎 Testing Search...")
    
    results = agent.search_formulas("area")
    test.assert_true(
        len(results) > 0,
        "Search for 'area' returns results"
    )
    
    results = agent.search_formulas("derivative")
    test.assert_true(
        len(results) > 0,
        "Search for 'derivative' returns results"
    )
    
    results = agent.search_formulas("xyzabc123")
    test.assert_equal(
        len(results),
        0,
        "Search for nonsense returns no results"
    )


def test_quadratic(agent, test):
    """Test quadratic equation solver"""
    print("\n🧮 Testing Quadratic Solver...")
    
    # Real roots
    x1, x2 = agent.quadratic_solve(1, -5, 6)
    test.assert_almost_equal(x1, 3.0, "Quadratic: x² - 5x + 6 = 0, x₁")
    test.assert_almost_equal(x2, 2.0, "Quadratic: x² - 5x + 6 = 0, x₂")
    
    # Complex roots
    x1, x2 = agent.quadratic_solve(1, 2, 5)
    test.assert_true(
        isinstance(x1, complex),
        "Quadratic with complex roots returns complex"
    )


def test_pythagorean(agent, test):
    """Test Pythagorean theorem"""
    print("\n📐 Testing Pythagorean Theorem...")
    
    c = agent.pythagorean(3, 4)
    test.assert_almost_equal(c, 5.0, "Pythagorean: 3-4-5 triangle")
    
    c = agent.pythagorean(5, 12)
    test.assert_almost_equal(c, 13.0, "Pythagorean: 5-12-13 triangle")
    
    a = agent.pythagorean(b=4, c=5)
    test.assert_almost_equal(a, 3.0, "Pythagorean: find leg a")


def test_geometry(agent, test):
    """Test geometry calculations"""
    print("\n⭕ Testing Geometry...")
    
    # Circle
    area = agent.circle_area(1)
    test.assert_almost_equal(area, 3.14159, "Circle area r=1", tolerance=0.001)
    
    circ = agent.circle_circumference(1)
    test.assert_almost_equal(circ, 6.28318, "Circle circumference r=1", tolerance=0.001)
    
    # Sphere
    vol = agent.sphere_volume(1)
    test.assert_almost_equal(vol, 4.18879, "Sphere volume r=1", tolerance=0.001)
    
    area = agent.sphere_surface_area(1)
    test.assert_almost_equal(area, 12.56637, "Sphere surface area r=1", tolerance=0.001)
    
    # Triangle
    area = agent.triangle_area(10, 5)
    test.assert_equal(area, 25.0, "Triangle area")
    
    # Heron's formula
    area = agent.heron_formula(3, 4, 5)
    test.assert_almost_equal(area, 6.0, "Heron's formula: 3-4-5 triangle")


def test_statistics(agent, test):
    """Test statistical calculations"""
    print("\n📊 Testing Statistics...")
    
    data = [2, 4, 6, 8, 10]
    
    mean = agent.mean(data)
    test.assert_equal(mean, 6.0, "Mean of [2,4,6,8,10]")
    
    var = agent.variance(data)
    test.assert_equal(var, 8.0, "Variance of [2,4,6,8,10]")
    
    std = agent.standard_deviation(data)
    test.assert_almost_equal(std, 2.828, "Std dev of [2,4,6,8,10]", tolerance=0.01)
    
    z = agent.z_score(10, 6, 2.828)
    test.assert_almost_equal(z, 1.414, "Z-score", tolerance=0.01)


def test_combinatorics(agent, test):
    """Test combinatorics"""
    print("\n🎲 Testing Combinatorics...")
    
    fact = agent.factorial(5)
    test.assert_equal(fact, 120, "5! = 120")
    
    comb = agent.combination(10, 3)
    test.assert_equal(comb, 120, "C(10,3) = 120")
    
    perm = agent.permutation(10, 3)
    test.assert_equal(perm, 720, "P(10,3) = 720")
    
    # Poker hands
    hands = agent.combination(52, 5)
    test.assert_equal(hands, 2598960, "C(52,5) = 2,598,960")


def test_series(agent, test):
    """Test series calculations"""
    print("\n➕ Testing Series...")
    
    # Arithmetic series: 2, 5, 8, 11, 14 (sum = 40)
    sum_arith = agent.arithmetic_series_sum(2, 5, 3)
    test.assert_equal(sum_arith, 40.0, "Arithmetic series sum")
    
    # Geometric series: 2, 4, 8, 16 (sum = 30)
    sum_geom = agent.geometric_series_sum(2, 2, 4)
    test.assert_equal(sum_geom, 30.0, "Geometric series sum")


def test_physics(agent, test):
    """Test physics calculations"""
    print("\n⚡ Testing Physics...")
    
    # Kinetic energy
    ke = agent.kinetic_energy(2, 10)
    test.assert_equal(ke, 100.0, "Kinetic energy: m=2, v=10")
    
    # Potential energy
    pe = agent.potential_energy(5, 10)
    test.assert_almost_equal(pe, 490.5, "Potential energy: m=5, h=10")
    
    # Ohm's law
    R = agent.ohms_law(V=12, I=2)
    test.assert_equal(R, 6.0, "Ohm's law: V=12, I=2 → R=6")
    
    I = agent.ohms_law(V=12, R=6)
    test.assert_equal(I, 2.0, "Ohm's law: V=12, R=6 → I=2")
    
    V = agent.ohms_law(I=2, R=6)
    test.assert_equal(V, 12.0, "Ohm's law: I=2, R=6 → V=12")


def test_trigonometry(agent, test):
    """Test trigonometry"""
    print("\n📐 Testing Trigonometry...")
    
    # Law of cosines: a=5, b=5, C=60° → c ≈ 5
    c = agent.law_of_cosines(5, 5, 60)
    test.assert_almost_equal(c, 5.0, "Law of cosines: equilateral triangle")
    
    # Law of cosines: a=3, b=4, C=90° → c = 5
    c = agent.law_of_cosines(3, 4, 90)
    test.assert_almost_equal(c, 5.0, "Law of cosines: right triangle")


def main():
    """Run all tests"""
    print("="*70)
    print("🧪 MATH AGENT TEST SUITE")
    print("="*70)
    
    # Initialize
    try:
        agent = MathAgent()
        print(f"✓ Loaded {agent.count_formulas()} formulas")
    except Exception as e:
        print(f"✗ Failed to initialize Math Agent: {e}")
        return False
    
    test = TestRunner()
    
    # Run tests
    test_database_loading(agent, test)
    test_formula_retrieval(agent, test)
    test_search(agent, test)
    test_quadratic(agent, test)
    test_pythagorean(agent, test)
    test_geometry(agent, test)
    test_statistics(agent, test)
    test_combinatorics(agent, test)
    test_series(agent, test)
    test_physics(agent, test)
    test_trigonometry(agent, test)
    
    # Summary
    success = test.summary()
    return success


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
