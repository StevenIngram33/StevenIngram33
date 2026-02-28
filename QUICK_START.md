# 🚀 Quick Start Guide - Math Agent

Get started with the Math Agent in 5 minutes!

## Installation

No installation needed! Just Python 3.7+

```bash
# Clone or download the files
cd math-agent

# Run the demo
python3 math_agent.py
```

## 3 Ways to Use Math Agent

### 1. Interactive CLI (Recommended for Beginners)

```bash
python3 interactive_cli.py
```

**Try these commands:**
```
math> help                          # Show all commands
math> list                          # List categories
math> list geometry                 # Show geometry formulas
math> search area                   # Search for formulas
math> calc quadratic 1 -5 6         # Solve x² - 5x + 6 = 0
math> calc circle 5                 # Circle calculations
math> calc mean 2 4 6 8 10          # Calculate mean
math> quit                          # Exit
```

### 2. Python Script (For Developers)

```python
from math_agent import MathAgent

# Create agent
agent = MathAgent()

# Search formulas
results = agent.search_formulas("pythagorean")
print(results[0].formula)  # "a² + b² = c²"

# Calculate
hypotenuse = agent.pythagorean(3, 4)  # 5.0
area = agent.circle_area(10)          # 314.159...
```

### 3. Run Examples

```bash
python3 example_usage.py
```

See comprehensive examples of all features.

## Common Tasks

### Find a Formula

```python
agent = MathAgent()

# Method 1: Search
results = agent.search_formulas("derivative")

# Method 2: Browse category
formulas = agent.get_category("calculus")

# Method 3: Direct access
formula = agent.get_formula("geometry", "circle_area")
print(formula.formula)  # "A = πr²"
```

### Solve Math Problems

```python
agent = MathAgent()

# Quadratic equation: 2x² + 3x - 2 = 0
x1, x2 = agent.quadratic_solve(2, 3, -2)
print(f"x = {x1} or {x2}")

# Right triangle
c = agent.pythagorean(a=5, b=12)  # c = 13

# Circle
area = agent.circle_area(7)
circumference = agent.circle_circumference(7)

# Statistics
data = [12, 15, 18, 20, 22, 25]
mean = agent.mean(data)
std = agent.standard_deviation(data)

# Combinatorics
poker_hands = agent.combination(52, 5)  # 2,598,960
```

### Browse Formulas

```python
agent = MathAgent()

# List all categories
for category in agent.list_categories():
    print(category)

# Show all formulas in a category
print(agent.display_category("trigonometry"))

# Display specific formula
formula = agent.get_formula("physics", "kinetic_energy")
print(agent.display_formula(formula))
```

## Quick Reference

### Most Used Calculations

```python
agent = MathAgent()

# Algebra
agent.quadratic_solve(a, b, c)           # Solve ax² + bx + c = 0
agent.arithmetic_series_sum(a1, n, d)    # Sum of arithmetic series
agent.geometric_series_sum(a1, r, n)     # Sum of geometric series

# Geometry
agent.pythagorean(a, b)                  # Find hypotenuse
agent.circle_area(r)                     # πr²
agent.sphere_volume(r)                   # (4/3)πr³
agent.triangle_area(base, height)        # (1/2)bh
agent.heron_formula(a, b, c)             # Triangle area from sides

# Statistics
agent.mean(values)                       # Average
agent.variance(values)                   # Variance
agent.standard_deviation(values)         # Std dev
agent.z_score(x, mu, sigma)              # Z-score

# Combinatorics
agent.factorial(n)                       # n!
agent.combination(n, r)                  # C(n,r)
agent.permutation(n, r)                  # P(n,r)

# Physics
agent.kinetic_energy(mass, velocity)     # (1/2)mv²
agent.potential_energy(mass, height)     # mgh
agent.ohms_law(V=12, I=2)                # Find R

# Trigonometry
agent.law_of_cosines(a, b, C_degrees)    # Find side c
```

### Search Tips

```python
# Search is case-insensitive and searches:
# - Formula names
# - Descriptions
# - Categories
# - Keys

agent.search_formulas("area")        # Find all area formulas
agent.search_formulas("derivative")  # Find derivative formulas
agent.search_formulas("energy")      # Find energy formulas
agent.search_formulas("trig")        # Find trigonometry formulas
```

## Interactive CLI Commands

```
BROWSING:
  list                    - List all categories
  list <category>         - Show formulas in category
  show <category> <key>   - Show specific formula
  all                     - Show all formulas
  
SEARCHING:
  search <query>          - Search formulas
  
CALCULATIONS:
  calc quadratic <a> <b> <c>
  calc pythagorean <a> <b>
  calc circle <radius>
  calc sphere <radius>
  calc triangle <base> <height>
  calc mean <values...>
  calc stddev <values...>
  calc combination <n> <r>
  calc permutation <n> <r>
  calc factorial <n>
  calc kinetic <mass> <velocity>
  calc potential <mass> <height>
```

## Examples

### Example 1: Solve Quadratic Equation

```python
from math_agent import MathAgent

agent = MathAgent()

# Solve: x² - 5x + 6 = 0
x1, x2 = agent.quadratic_solve(1, -5, 6)
print(f"Solutions: x₁ = {x1}, x₂ = {x2}")
# Output: Solutions: x₁ = 3.0, x₂ = 2.0
```

### Example 2: Calculate Circle Properties

```python
agent = MathAgent()

radius = 5
area = agent.circle_area(radius)
circumference = agent.circle_circumference(radius)

print(f"Circle with radius {radius}:")
print(f"  Area: {area:.2f}")
print(f"  Circumference: {circumference:.2f}")
```

### Example 3: Statistical Analysis

```python
agent = MathAgent()

data = [12, 15, 18, 20, 22, 25, 28, 30]

print(f"Dataset: {data}")
print(f"Mean: {agent.mean(data):.2f}")
print(f"Std Dev: {agent.standard_deviation(data):.2f}")

# Calculate z-score for value 30
mu = agent.mean(data)
sigma = agent.standard_deviation(data)
z = agent.z_score(30, mu, sigma)
print(f"Z-score for 30: {z:.2f}")
```

### Example 4: Physics Problem

```python
agent = MathAgent()

# A 5kg object moving at 20 m/s
mass = 5
velocity = 20

ke = agent.kinetic_energy(mass, velocity)
print(f"Kinetic Energy: {ke} J")

# Same object at height 10m
height = 10
pe = agent.potential_energy(mass, height)
print(f"Potential Energy: {pe:.2f} J")

# Total mechanical energy
total = ke + pe
print(f"Total Energy: {total:.2f} J")
```

### Example 5: Combinatorics

```python
agent = MathAgent()

# How many 5-card poker hands?
hands = agent.combination(52, 5)
print(f"Possible poker hands: {hands:,}")

# How many ways to arrange 3 letters from 26?
arrangements = agent.permutation(26, 3)
print(f"3-letter arrangements: {arrangements:,}")
```

## Tips & Tricks

1. **Reuse the agent**: Create once, use many times
   ```python
   agent = MathAgent()  # Create once
   # Use for multiple calculations
   ```

2. **Search first**: Don't remember the exact formula? Search!
   ```python
   results = agent.search_formulas("sphere")
   ```

3. **Interactive mode**: Great for exploration
   ```bash
   python3 interactive_cli.py
   ```

4. **Check examples**: See `example_usage.py` for more ideas

5. **Read API docs**: See `API_REFERENCE.md` for complete documentation

## Next Steps

- 📖 Read the full [README.md](README.md)
- 📚 Check [API_REFERENCE.md](API_REFERENCE.md) for detailed docs
- 🎯 Run `python3 example_usage.py` for comprehensive examples
- 🤖 Try `python3 interactive_cli.py` for interactive mode
- 🔧 Extend the database by adding formulas to `math_formulas_db.json`

## Troubleshooting

**Problem**: `FileNotFoundError: math_formulas_db.json`
**Solution**: Make sure you're in the correct directory with the JSON file

**Problem**: Import error
**Solution**: Make sure `math_agent.py` is in the same directory

**Problem**: Calculation error
**Solution**: Check that you're providing the correct number and type of arguments

## Getting Help

```python
# In Python
help(MathAgent)
help(agent.quadratic_solve)

# In CLI
math> help
```

---

**Happy calculating! 🎉**
