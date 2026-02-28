# 📖 Math Agent - Real-World Examples

Practical examples showing how to use the Math Agent for real-world problems.

## Table of Contents

1. [Student Homework Helper](#student-homework-helper)
2. [Physics Problem Solver](#physics-problem-solver)
3. [Data Analysis](#data-analysis)
4. [Engineering Calculations](#engineering-calculations)
5. [Probability & Statistics](#probability--statistics)
6. [Game Development](#game-development)
7. [Financial Calculations](#financial-calculations)

---

## Student Homework Helper

### Example 1: Algebra Homework

**Problem**: Solve the equation 2x² - 7x + 3 = 0

```python
from math_agent import MathAgent

agent = MathAgent()

# First, look up the formula
formula = agent.get_formula("algebra", "quadratic_formula")
print(f"Formula: {formula.formula}")
print(f"Description: {formula.description}\n")

# Solve the equation
a, b, c = 2, -7, 3
x1, x2 = agent.quadratic_solve(a, b, c)

print(f"Solving: {a}x² + {b}x + {c} = 0")
print(f"Solutions: x₁ = {x1}, x₂ = {x2}")
```

**Output**:
```
Formula: x = (-b ± sqrt(b² - 4ac)) / (2a)
Description: Solves quadratic equations of the form ax² + bx + c = 0

Solving: 2x² + -7x + 3 = 0
Solutions: x₁ = 3.0, x₂ = 0.5
```

### Example 2: Geometry Homework

**Problem**: A right triangle has legs of 8 and 15. Find the hypotenuse.

```python
agent = MathAgent()

a, b = 8, 15
c = agent.pythagorean(a, b)

print(f"Right triangle with legs a={a} and b={b}")
print(f"Hypotenuse: c = {c}")

# Verify using Pythagorean theorem
print(f"\nVerification: {a}² + {b}² = {a**2} + {b**2} = {a**2 + b**2}")
print(f"c² = {c}² = {c**2}")
```

### Example 3: Find Triangle Area

**Problem**: Find the area of a triangle with sides 7, 8, and 9.

```python
agent = MathAgent()

a, b, c = 7, 8, 9
area = agent.heron_formula(a, b, c)

print(f"Triangle with sides {a}, {b}, {c}")
print(f"Area (Heron's formula): {area:.2f} square units")
```

---

## Physics Problem Solver

### Example 4: Energy Conservation

**Problem**: A 10kg object is dropped from 50m height. Find its kinetic energy just before hitting the ground.

```python
agent = MathAgent()

mass = 10  # kg
height = 50  # m
g = 9.81  # m/s²

# At the top: all potential energy
pe_initial = agent.potential_energy(mass, height, g)
print(f"Initial potential energy: {pe_initial:.2f} J")

# At the bottom: all kinetic energy (conservation of energy)
ke_final = pe_initial
print(f"Final kinetic energy: {ke_final:.2f} J")

# Find velocity: KE = (1/2)mv²
# v = sqrt(2*KE/m)
import math
velocity = math.sqrt(2 * ke_final / mass)
print(f"Final velocity: {velocity:.2f} m/s")

# Verify
ke_check = agent.kinetic_energy(mass, velocity)
print(f"Verification: KE = {ke_check:.2f} J")
```

### Example 5: Electrical Circuit

**Problem**: A circuit has a 12V battery and 3Ω resistor. Find the current and power.

```python
agent = MathAgent()

V = 12  # Volts
R = 3   # Ohms

# Find current using Ohm's law
I = agent.ohms_law(V=V, R=R)
print(f"Voltage: {V}V")
print(f"Resistance: {R}Ω")
print(f"Current: {I}A")

# Calculate power: P = VI
P = V * I
print(f"Power: {P}W")
```

### Example 6: Projectile Motion

**Problem**: Calculate the range of a projectile launched at 45° with initial velocity 20 m/s.

```python
agent = MathAgent()
import math

v0 = 20  # m/s
angle = 45  # degrees
g = 9.81  # m/s²

# Range formula: R = v₀² * sin(2θ) / g
angle_rad = math.radians(angle)
range_distance = (v0**2 * math.sin(2 * angle_rad)) / g

print(f"Initial velocity: {v0} m/s")
print(f"Launch angle: {angle}°")
print(f"Range: {range_distance:.2f} m")

# Maximum height: h = v₀² * sin²(θ) / (2g)
max_height = (v0**2 * math.sin(angle_rad)**2) / (2 * g)
print(f"Maximum height: {max_height:.2f} m")
```

---

## Data Analysis

### Example 7: Test Score Analysis

**Problem**: Analyze test scores and identify outliers.

```python
agent = MathAgent()

scores = [85, 92, 78, 95, 88, 76, 91, 84, 89, 93, 45, 87]

mean = agent.mean(scores)
std_dev = agent.standard_deviation(scores)

print(f"Test Scores: {scores}")
print(f"Mean: {mean:.2f}")
print(f"Standard Deviation: {std_dev:.2f}")

# Find outliers (z-score > 2 or < -2)
print("\nOutlier Analysis:")
for score in scores:
    z = agent.z_score(score, mean, std_dev)
    if abs(z) > 2:
        print(f"  Score {score}: z-score = {z:.2f} (OUTLIER)")
    else:
        print(f"  Score {score}: z-score = {z:.2f}")
```

### Example 8: Sales Performance

**Problem**: Compare sales performance across quarters.

```python
agent = MathAgent()

q1_sales = [12000, 15000, 13000, 14000, 16000]
q2_sales = [18000, 19000, 17000, 20000, 21000]

print("Q1 Sales Analysis:")
print(f"  Mean: ${agent.mean(q1_sales):,.2f}")
print(f"  Std Dev: ${agent.standard_deviation(q1_sales):,.2f}")

print("\nQ2 Sales Analysis:")
print(f"  Mean: ${agent.mean(q2_sales):,.2f}")
print(f"  Std Dev: ${agent.standard_deviation(q2_sales):,.2f}")

# Calculate improvement
improvement = ((agent.mean(q2_sales) - agent.mean(q1_sales)) / agent.mean(q1_sales)) * 100
print(f"\nImprovement: {improvement:.1f}%")
```

---

## Engineering Calculations

### Example 9: Circular Tank Design

**Problem**: Design a circular water tank with 5m radius. Calculate volume and surface area.

```python
agent = MathAgent()

radius = 5  # meters
height = 3  # meters

# Base area
base_area = agent.circle_area(radius)
print(f"Tank radius: {radius}m")
print(f"Base area: {base_area:.2f} m²")

# Volume (cylinder)
volume = base_area * height
print(f"Volume: {volume:.2f} m³")
print(f"Capacity: {volume * 1000:.0f} liters")

# Surface area (including top and bottom)
circumference = agent.circle_circumference(radius)
side_area = circumference * height
total_area = 2 * base_area + side_area
print(f"Total surface area: {total_area:.2f} m²")
```

### Example 10: Spherical Storage Tank

**Problem**: Calculate the capacity of a spherical tank with 4m radius.

```python
agent = MathAgent()

radius = 4  # meters

volume = agent.sphere_volume(radius)
surface_area = agent.sphere_surface_area(radius)

print(f"Spherical tank radius: {radius}m")
print(f"Volume: {volume:.2f} m³")
print(f"Capacity: {volume * 1000:.0f} liters")
print(f"Surface area: {surface_area:.2f} m²")

# Material needed (with 10% extra)
material_needed = surface_area * 1.1
print(f"Material needed (with 10% extra): {material_needed:.2f} m²")
```

---

## Probability & Statistics

### Example 11: Lottery Probability

**Problem**: What's the probability of winning a lottery where you pick 6 numbers from 49?

```python
agent = MathAgent()

total_numbers = 49
pick_numbers = 6

total_combinations = agent.combination(total_numbers, pick_numbers)

print(f"Lottery: Pick {pick_numbers} from {total_numbers}")
print(f"Total combinations: {total_combinations:,}")
print(f"Probability of winning: 1 in {total_combinations:,}")
print(f"Percentage: {(1/total_combinations)*100:.8f}%")
```

### Example 12: Poker Hands

**Problem**: Calculate probabilities of different poker hands.

```python
agent = MathAgent()

total_hands = agent.combination(52, 5)
print(f"Total 5-card poker hands: {total_hands:,}\n")

# Royal flush: 4 ways (one per suit)
royal_flush = 4
print(f"Royal Flush:")
print(f"  Ways: {royal_flush}")
print(f"  Probability: {(royal_flush/total_hands)*100:.6f}%")

# Four of a kind: 13 ranks × 48 remaining cards
four_kind = 13 * 48
print(f"\nFour of a Kind:")
print(f"  Ways: {four_kind:,}")
print(f"  Probability: {(four_kind/total_hands)*100:.4f}%")

# Full house: 13 ranks for trips × C(4,3) × 12 ranks for pair × C(4,2)
full_house = 13 * agent.combination(4, 3) * 12 * agent.combination(4, 2)
print(f"\nFull House:")
print(f"  Ways: {full_house:,}")
print(f"  Probability: {(full_house/total_hands)*100:.4f}%")
```

### Example 13: Team Selection

**Problem**: How many ways can you select a team of 5 from 12 players?

```python
agent = MathAgent()

total_players = 12
team_size = 5

ways = agent.combination(total_players, team_size)

print(f"Select {team_size} players from {total_players}")
print(f"Number of ways: {ways:,}")

# If order matters (captain, vice-captain, etc.)
ordered_ways = agent.permutation(total_players, team_size)
print(f"If positions matter: {ordered_ways:,} ways")
```

---

## Game Development

### Example 14: Distance Calculation

**Problem**: Calculate distance between two points in a 2D game.

```python
agent = MathAgent()

# Player position
x1, y1 = 10, 20

# Enemy position
x2, y2 = 40, 60

# Distance = sqrt((x2-x1)² + (y2-y1)²)
# This is Pythagorean theorem!
dx = x2 - x1
dy = y2 - y1

distance = agent.pythagorean(dx, dy)

print(f"Player at ({x1}, {y1})")
print(f"Enemy at ({x2}, {y2})")
print(f"Distance: {distance:.2f} units")
```

### Example 15: Circular Collision Detection

**Problem**: Check if two circular objects collide.

```python
agent = MathAgent()

# Circle 1: center (10, 10), radius 5
x1, y1, r1 = 10, 10, 5

# Circle 2: center (20, 15), radius 3
x2, y2, r2 = 20, 15, 3

# Distance between centers
dx = x2 - x1
dy = y2 - y1
distance = agent.pythagorean(dx, dy)

# Collision if distance < sum of radii
collision = distance < (r1 + r2)

print(f"Circle 1: center ({x1}, {y1}), radius {r1}")
print(f"Circle 2: center ({x2}, {y2}), radius {r2}")
print(f"Distance between centers: {distance:.2f}")
print(f"Sum of radii: {r1 + r2}")
print(f"Collision: {'YES' if collision else 'NO'}")
```

---

## Financial Calculations

### Example 16: Investment Growth

**Problem**: Calculate compound interest using geometric series.

```python
agent = MathAgent()

principal = 10000  # Initial investment
rate = 0.05  # 5% annual return
years = 10

# Each year multiplies by (1 + rate)
# This is a geometric series with r = (1 + rate)
multiplier = 1 + rate

# Final amount = principal × (1 + rate)^years
final_amount = principal * (multiplier ** years)

print(f"Initial investment: ${principal:,.2f}")
print(f"Annual return: {rate*100}%")
print(f"Years: {years}")
print(f"Final amount: ${final_amount:,.2f}")
print(f"Total gain: ${final_amount - principal:,.2f}")
```

### Example 17: Loan Payment Analysis

**Problem**: Analyze monthly payments on a loan.

```python
agent = MathAgent()

loan_amount = 200000  # $200,000 loan
annual_rate = 0.045  # 4.5% annual interest
years = 30

monthly_rate = annual_rate / 12
num_payments = years * 12

# Monthly payment formula (not in database, but we can calculate)
# M = P × [r(1+r)^n] / [(1+r)^n - 1]
numerator = loan_amount * monthly_rate * ((1 + monthly_rate) ** num_payments)
denominator = ((1 + monthly_rate) ** num_payments) - 1
monthly_payment = numerator / denominator

total_paid = monthly_payment * num_payments
total_interest = total_paid - loan_amount

print(f"Loan amount: ${loan_amount:,.2f}")
print(f"Annual rate: {annual_rate*100}%")
print(f"Term: {years} years")
print(f"Monthly payment: ${monthly_payment:,.2f}")
print(f"Total paid: ${total_paid:,.2f}")
print(f"Total interest: ${total_interest:,.2f}")
```

---

## Batch Processing

### Example 18: Process Multiple Datasets

```python
agent = MathAgent()

datasets = {
    "Class A": [85, 90, 78, 92, 88],
    "Class B": [75, 80, 85, 78, 82],
    "Class C": [95, 92, 98, 94, 96]
}

print("Class Performance Analysis\n")
print(f"{'Class':<10} {'Mean':<10} {'Std Dev':<10} {'Grade'}")
print("-" * 45)

for class_name, scores in datasets.items():
    mean = agent.mean(scores)
    std = agent.standard_deviation(scores)
    
    # Assign grade based on mean
    if mean >= 90:
        grade = "A"
    elif mean >= 80:
        grade = "B"
    elif mean >= 70:
        grade = "C"
    else:
        grade = "D"
    
    print(f"{class_name:<10} {mean:<10.2f} {std:<10.2f} {grade}")
```

---

## Tips for Real-World Usage

1. **Combine formulas**: Use multiple formulas together for complex problems
2. **Verify results**: Use the agent to verify manual calculations
3. **Explore categories**: Browse categories to discover useful formulas
4. **Search first**: Use search to find relevant formulas quickly
5. **Check examples**: Look at formula examples for usage guidance

---

**For more examples, run:**
```bash
python3 example_usage.py
python3 math_agent.py
```
