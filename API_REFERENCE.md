# 📚 Math Agent API Reference

Complete API documentation for the Math Agent system.

## Table of Contents

1. [MathAgent Class](#mathagent-class)
2. [Formula Class](#formula-class)
3. [Database Methods](#database-methods)
4. [Computation Methods](#computation-methods)
5. [Formula Database Structure](#formula-database-structure)

---

## MathAgent Class

### Constructor

```python
MathAgent(db_path: str = "math_formulas_db.json")
```

Initialize the Math Agent with a formula database.

**Parameters:**
- `db_path` (str): Path to the JSON database file. Default: "math_formulas_db.json"

**Example:**
```python
agent = MathAgent()
# or with custom database
agent = MathAgent("custom_formulas.json")
```

---

## Formula Class

A dataclass representing a mathematical formula.

**Attributes:**
- `name` (str): Human-readable name of the formula
- `formula` (str): Mathematical expression
- `description` (str): What the formula does
- `variables` (Dict[str, str]): Variable descriptions
- `category` (str): Category the formula belongs to
- `key` (str): Unique identifier within category
- `example` (Optional[str]): Example usage

---

## Database Methods

### load_database()

```python
load_database() -> None
```

Load the formula database from JSON file. Called automatically on initialization.

**Raises:**
- `FileNotFoundError`: If database file doesn't exist
- `json.JSONDecodeError`: If JSON is invalid

---

### count_formulas()

```python
count_formulas() -> int
```

Count total number of formulas in database.

**Returns:** Total formula count

**Example:**
```python
total = agent.count_formulas()  # 49
```

---

### list_categories()

```python
list_categories() -> List[str]
```

Get list of all formula categories.

**Returns:** List of category names

**Example:**
```python
categories = agent.list_categories()
# ['algebra', 'calculus', 'geometry', ...]
```

---

### get_category()

```python
get_category(category: str) -> Optional[Dict[str, Formula]]
```

Get all formulas in a specific category.

**Parameters:**
- `category` (str): Category name

**Returns:** Dictionary of formulas or None if category doesn't exist

**Example:**
```python
geometry_formulas = agent.get_category("geometry")
for key, formula in geometry_formulas.items():
    print(formula.name)
```

---

### get_formula()

```python
get_formula(category: str, key: str) -> Optional[Formula]
```

Get a specific formula by category and key.

**Parameters:**
- `category` (str): Category name
- `key` (str): Formula key

**Returns:** Formula object or None if not found

**Example:**
```python
formula = agent.get_formula("geometry", "pythagorean_theorem")
print(formula.formula)  # "a² + b² = c²"
```

---

### search_formulas()

```python
search_formulas(query: str) -> List[Formula]
```

Search for formulas by name, description, category, or key.

**Parameters:**
- `query` (str): Search query (case-insensitive)

**Returns:** List of matching Formula objects

**Example:**
```python
results = agent.search_formulas("derivative")
for formula in results:
    print(f"{formula.name}: {formula.formula}")
```

---

### display_formula()

```python
display_formula(formula: Formula, detailed: bool = True) -> str
```

Format formula for display.

**Parameters:**
- `formula` (Formula): Formula to display
- `detailed` (bool): Include variable descriptions. Default: True

**Returns:** Formatted string

**Example:**
```python
formula = agent.get_formula("algebra", "quadratic_formula")
print(agent.display_formula(formula))
```

---

### display_category()

```python
display_category(category: str) -> str
```

Display all formulas in a category.

**Parameters:**
- `category` (str): Category name

**Returns:** Formatted string with all formulas

**Example:**
```python
print(agent.display_category("trigonometry"))
```

---

### list_all_formulas()

```python
list_all_formulas(brief: bool = True) -> str
```

List all formulas in the database.

**Parameters:**
- `brief` (bool): Show only names (True) or include formulas (False)

**Returns:** Formatted string

**Example:**
```python
print(agent.list_all_formulas(brief=False))
```

---

## Computation Methods

### Algebra

#### quadratic_solve()

```python
quadratic_solve(a: float, b: float, c: float) -> Tuple[complex, complex]
```

Solve quadratic equation ax² + bx + c = 0.

**Parameters:**
- `a`, `b`, `c` (float): Coefficients

**Returns:** Tuple of two solutions (may be complex)

**Example:**
```python
x1, x2 = agent.quadratic_solve(1, -5, 6)
# x1 = 3.0, x2 = 2.0
```

---

#### arithmetic_series_sum()

```python
arithmetic_series_sum(a1: float, n: int, d: float) -> float
```

Calculate sum of arithmetic series.

**Parameters:**
- `a1` (float): First term
- `n` (int): Number of terms
- `d` (float): Common difference

**Returns:** Sum of series

**Example:**
```python
# Sum of 2, 5, 8, 11, ... (10 terms)
sum_val = agent.arithmetic_series_sum(2, 10, 3)
```

---

#### geometric_series_sum()

```python
geometric_series_sum(a1: float, r: float, n: int) -> float
```

Calculate sum of geometric series.

**Parameters:**
- `a1` (float): First term
- `r` (float): Common ratio
- `n` (int): Number of terms

**Returns:** Sum of series

**Example:**
```python
# Sum of 3, 6, 12, 24, ... (8 terms)
sum_val = agent.geometric_series_sum(3, 2, 8)
```

---

### Geometry

#### pythagorean()

```python
pythagorean(a: Optional[float] = None, 
            b: Optional[float] = None, 
            c: Optional[float] = None) -> float
```

Solve Pythagorean theorem a² + b² = c². Provide any two values.

**Parameters:**
- `a`, `b`, `c` (Optional[float]): Triangle sides

**Returns:** The missing side

**Raises:** ValueError if not exactly 2 values provided

**Example:**
```python
c = agent.pythagorean(a=3, b=4)  # Find hypotenuse: 5.0
a = agent.pythagorean(b=4, c=5)  # Find leg: 3.0
```

---

#### circle_area()

```python
circle_area(radius: float) -> float
```

Calculate area of circle.

**Example:**
```python
area = agent.circle_area(5)  # 78.54
```

---

#### circle_circumference()

```python
circle_circumference(radius: float) -> float
```

Calculate circumference of circle.

**Example:**
```python
circ = agent.circle_circumference(5)  # 31.42
```

---

#### sphere_volume()

```python
sphere_volume(radius: float) -> float
```

Calculate volume of sphere.

**Example:**
```python
vol = agent.sphere_volume(5)  # 523.60
```

---

#### sphere_surface_area()

```python
sphere_surface_area(radius: float) -> float
```

Calculate surface area of sphere.

**Example:**
```python
area = agent.sphere_surface_area(5)  # 314.16
```

---

#### triangle_area()

```python
triangle_area(base: float, height: float) -> float
```

Calculate area of triangle.

**Example:**
```python
area = agent.triangle_area(10, 6)  # 30.0
```

---

#### heron_formula()

```python
heron_formula(a: float, b: float, c: float) -> float
```

Calculate triangle area using Heron's formula.

**Parameters:**
- `a`, `b`, `c` (float): Side lengths

**Example:**
```python
area = agent.heron_formula(3, 4, 5)  # 6.0
```

---

### Statistics

#### mean()

```python
mean(values: List[float]) -> float
```

Calculate arithmetic mean.

**Example:**
```python
avg = agent.mean([2, 4, 6, 8, 10])  # 6.0
```

---

#### variance()

```python
variance(values: List[float]) -> float
```

Calculate variance.

**Example:**
```python
var = agent.variance([2, 4, 6, 8, 10])  # 8.0
```

---

#### standard_deviation()

```python
standard_deviation(values: List[float]) -> float
```

Calculate standard deviation.

**Example:**
```python
std = agent.standard_deviation([2, 4, 6, 8, 10])  # 2.83
```

---

#### z_score()

```python
z_score(x: float, mu: float, sigma: float) -> float
```

Calculate z-score.

**Parameters:**
- `x` (float): Value
- `mu` (float): Mean
- `sigma` (float): Standard deviation

**Example:**
```python
z = agent.z_score(30, 25, 5)  # 1.0
```

---

### Combinatorics

#### factorial()

```python
factorial(n: int) -> int
```

Calculate factorial.

**Example:**
```python
result = agent.factorial(5)  # 120
```

---

#### combination()

```python
combination(n: int, r: int) -> int
```

Calculate combination C(n,r).

**Example:**
```python
result = agent.combination(10, 3)  # 120
```

---

#### permutation()

```python
permutation(n: int, r: int) -> int
```

Calculate permutation P(n,r).

**Example:**
```python
result = agent.permutation(10, 3)  # 720
```

---

### Physics

#### kinetic_energy()

```python
kinetic_energy(mass: float, velocity: float) -> float
```

Calculate kinetic energy.

**Parameters:**
- `mass` (float): Mass in kg
- `velocity` (float): Velocity in m/s

**Returns:** Energy in Joules

**Example:**
```python
ke = agent.kinetic_energy(5, 20)  # 1000.0 J
```

---

#### potential_energy()

```python
potential_energy(mass: float, height: float, g: float = 9.81) -> float
```

Calculate gravitational potential energy.

**Parameters:**
- `mass` (float): Mass in kg
- `height` (float): Height in m
- `g` (float): Gravitational acceleration. Default: 9.81 m/s²

**Returns:** Energy in Joules

**Example:**
```python
pe = agent.potential_energy(5, 10)  # 490.5 J
```

---

#### ohms_law()

```python
ohms_law(V: Optional[float] = None, 
         I: Optional[float] = None, 
         R: Optional[float] = None) -> float
```

Apply Ohm's law V = IR. Provide any two values.

**Parameters:**
- `V` (Optional[float]): Voltage in V
- `I` (Optional[float]): Current in A
- `R` (Optional[float]): Resistance in Ω

**Returns:** The missing value

**Raises:** ValueError if not exactly 2 values provided

**Example:**
```python
R = agent.ohms_law(V=12, I=2)  # 6.0 Ω
I = agent.ohms_law(V=12, R=6)  # 2.0 A
V = agent.ohms_law(I=2, R=6)   # 12.0 V
```

---

### Trigonometry

#### law_of_cosines()

```python
law_of_cosines(a: float, b: float, C_degrees: float) -> float
```

Calculate side c using law of cosines.

**Parameters:**
- `a`, `b` (float): Two sides
- `C_degrees` (float): Angle between them in degrees

**Returns:** Third side c

**Example:**
```python
c = agent.law_of_cosines(5, 7, 60)  # 6.245
```

---

## Formula Database Structure

The JSON database follows this structure:

```json
{
  "category_name": {
    "formula_key": {
      "name": "Human-readable name",
      "formula": "Mathematical expression",
      "description": "What the formula does",
      "variables": {
        "var1": "description",
        "var2": "description"
      },
      "example": "Optional example usage"
    }
  }
}
```

### Categories

- `algebra`: Algebraic formulas
- `calculus`: Differential and integral calculus
- `geometry`: Geometric shapes and theorems
- `trigonometry`: Trigonometric identities
- `statistics`: Statistical measures
- `linear_algebra`: Vectors and matrices
- `physics`: Physics formulas
- `number_theory`: Number theoretic functions
- `complex_numbers`: Complex number operations

---

## Error Handling

All methods may raise:
- `ValueError`: Invalid input parameters
- `ZeroDivisionError`: Division by zero in calculations
- `FileNotFoundError`: Database file not found
- `json.JSONDecodeError`: Invalid JSON in database

**Example:**
```python
try:
    result = agent.pythagorean(a=3)  # Missing second parameter
except ValueError as e:
    print(f"Error: {e}")
```

---

## Best Practices

1. **Reuse Agent Instance**: Create one MathAgent instance and reuse it
   ```python
   agent = MathAgent()  # Create once
   # Use multiple times
   ```

2. **Search Before Browsing**: Use search to find formulas quickly
   ```python
   results = agent.search_formulas("energy")
   ```

3. **Handle Optional Parameters**: Check return values for None
   ```python
   formula = agent.get_formula("geometry", "circle_area")
   if formula:
       print(formula.formula)
   ```

4. **Validate Inputs**: Catch ValueError for invalid computations
   ```python
   try:
       result = agent.combination(5, 10)  # Invalid: r > n
   except ValueError:
       print("Invalid combination")
   ```

---

## Complete Example

```python
from math_agent import MathAgent

# Initialize
agent = MathAgent()

# Browse categories
categories = agent.list_categories()
print(f"Available: {', '.join(categories)}")

# Search for formulas
results = agent.search_formulas("circle")
for formula in results:
    print(f"Found: {formula.name}")

# Get specific formula
formula = agent.get_formula("geometry", "circle_area")
print(agent.display_formula(formula))

# Perform calculations
area = agent.circle_area(5)
circ = agent.circle_circumference(5)
print(f"Circle r=5: Area={area:.2f}, Circumference={circ:.2f}")

# Statistics
data = [10, 20, 30, 40, 50]
print(f"Mean: {agent.mean(data)}")
print(f"Std Dev: {agent.standard_deviation(data):.2f}")

# Solve equations
x1, x2 = agent.quadratic_solve(1, -5, 6)
print(f"Solutions: {x1}, {x2}")
```

---

**For more examples, see `example_usage.py`**
