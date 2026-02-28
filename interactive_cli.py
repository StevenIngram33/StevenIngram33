#!/usr/bin/env python3
"""
Interactive CLI for Math Agent
Provides a command-line interface for exploring and using mathematical formulas
"""

import sys
from math_agent import MathAgent


class MathAgentCLI:
    """Interactive command-line interface for Math Agent"""
    
    def __init__(self):
        self.agent = MathAgent()
        self.running = True
    
    def print_header(self):
        """Print CLI header"""
        print("\n" + "="*70)
        print("🤖 MATH AGENT - Interactive Formula Database")
        print("="*70)
        print(f"Loaded {self.agent.count_formulas()} formulas from {len(self.agent.list_categories())} categories")
        print("\nType 'help' for available commands or 'quit' to exit")
        print("="*70 + "\n")
    
    def print_help(self):
        """Print help information"""
        help_text = """
📖 AVAILABLE COMMANDS:

BROWSING:
  list                    - List all formula categories
  list <category>         - List formulas in a category
  show <category> <key>   - Show specific formula details
  all                     - Show all formulas (brief)
  
SEARCHING:
  search <query>          - Search formulas by keyword
  find <query>            - Same as search
  
COMPUTATIONS:
  calc quadratic <a> <b> <c>              - Solve ax² + bx + c = 0
  calc pythagorean <a> <b>                - Find hypotenuse
  calc circle <radius>                    - Circle area and circumference
  calc sphere <radius>                    - Sphere volume and surface area
  calc triangle <base> <height>           - Triangle area
  calc mean <values...>                   - Calculate mean
  calc stddev <values...>                 - Calculate standard deviation
  calc combination <n> <r>                - Calculate C(n,r)
  calc permutation <n> <r>                - Calculate P(n,r)
  calc factorial <n>                      - Calculate n!
  calc kinetic <mass> <velocity>          - Kinetic energy
  calc potential <mass> <height>          - Potential energy
  
UTILITIES:
  help                    - Show this help message
  clear                   - Clear screen
  quit / exit             - Exit the program

EXAMPLES:
  search area
  list geometry
  show calculus power_rule
  calc quadratic 1 -5 6
  calc mean 2 4 6 8 10
  calc combination 10 3
"""
        print(help_text)
    
    def handle_list(self, args):
        """Handle list command"""
        if not args:
            # List all categories
            print("\n📚 FORMULA CATEGORIES:\n")
            for i, category in enumerate(self.agent.list_categories(), 1):
                count = len(self.agent.formulas[category])
                print(f"  {i}. {category.replace('_', ' ').title()} ({count} formulas)")
            print(f"\nTotal: {self.agent.count_formulas()} formulas")
            print("\nUse 'list <category>' to see formulas in a category")
        else:
            # List formulas in category
            category = args[0].lower().replace(' ', '_')
            if category in self.agent.formulas:
                print(self.agent.display_category(category))
            else:
                print(f"❌ Category '{args[0]}' not found")
                print(f"Available categories: {', '.join(self.agent.list_categories())}")
    
    def handle_show(self, args):
        """Handle show command"""
        if len(args) < 2:
            print("❌ Usage: show <category> <formula_key>")
            print("Example: show geometry pythagorean_theorem")
            return
        
        category = args[0].lower().replace(' ', '_')
        key = args[1].lower()
        
        formula = self.agent.get_formula(category, key)
        if formula:
            print(self.agent.display_formula(formula))
        else:
            print(f"❌ Formula '{key}' not found in category '{category}'")
    
    def handle_search(self, args):
        """Handle search command"""
        if not args:
            print("❌ Usage: search <query>")
            return
        
        query = ' '.join(args)
        results = self.agent.search_formulas(query)
        
        if results:
            print(f"\n🔍 Found {len(results)} formula(s) matching '{query}':\n")
            for formula in results:
                print(f"• {formula.name} ({formula.category})")
                print(f"  {formula.formula}")
                print(f"  → {formula.description}\n")
        else:
            print(f"❌ No formulas found matching '{query}'")
    
    def handle_calc(self, args):
        """Handle calculation commands"""
        if not args:
            print("❌ Usage: calc <operation> <values...>")
            print("Type 'help' to see available calculations")
            return
        
        operation = args[0].lower()
        values = args[1:]
        
        try:
            if operation == "quadratic":
                if len(values) != 3:
                    print("❌ Usage: calc quadratic <a> <b> <c>")
                    return
                a, b, c = map(float, values)
                x1, x2 = self.agent.quadratic_solve(a, b, c)
                print(f"\n📐 Solving {a}x² + {b}x + {c} = 0")
                print(f"   Solutions: x₁ = {x1}, x₂ = {x2}")
            
            elif operation == "pythagorean":
                if len(values) != 2:
                    print("❌ Usage: calc pythagorean <a> <b>")
                    return
                a, b = map(float, values)
                c = self.agent.pythagorean(a, b)
                print(f"\n📐 Right triangle with legs a={a}, b={b}")
                print(f"   Hypotenuse: c = {c}")
            
            elif operation == "circle":
                if len(values) != 1:
                    print("❌ Usage: calc circle <radius>")
                    return
                r = float(values[0])
                area = self.agent.circle_area(r)
                circ = self.agent.circle_circumference(r)
                print(f"\n⭕ Circle with radius {r}")
                print(f"   Area: {area:.4f}")
                print(f"   Circumference: {circ:.4f}")
            
            elif operation == "sphere":
                if len(values) != 1:
                    print("❌ Usage: calc sphere <radius>")
                    return
                r = float(values[0])
                vol = self.agent.sphere_volume(r)
                area = self.agent.sphere_surface_area(r)
                print(f"\n🌐 Sphere with radius {r}")
                print(f"   Volume: {vol:.4f}")
                print(f"   Surface Area: {area:.4f}")
            
            elif operation == "triangle":
                if len(values) != 2:
                    print("❌ Usage: calc triangle <base> <height>")
                    return
                base, height = map(float, values)
                area = self.agent.triangle_area(base, height)
                print(f"\n🔺 Triangle with base={base}, height={height}")
                print(f"   Area: {area}")
            
            elif operation == "mean":
                if len(values) < 2:
                    print("❌ Usage: calc mean <value1> <value2> ...")
                    return
                data = list(map(float, values))
                mean = self.agent.mean(data)
                print(f"\n📊 Dataset: {data}")
                print(f"   Mean: {mean}")
            
            elif operation == "stddev":
                if len(values) < 2:
                    print("❌ Usage: calc stddev <value1> <value2> ...")
                    return
                data = list(map(float, values))
                mean = self.agent.mean(data)
                stddev = self.agent.standard_deviation(data)
                print(f"\n📊 Dataset: {data}")
                print(f"   Mean: {mean:.4f}")
                print(f"   Standard Deviation: {stddev:.4f}")
            
            elif operation == "combination":
                if len(values) != 2:
                    print("❌ Usage: calc combination <n> <r>")
                    return
                n, r = map(int, values)
                result = self.agent.combination(n, r)
                print(f"\n🎲 C({n}, {r}) = {result:,}")
            
            elif operation == "permutation":
                if len(values) != 2:
                    print("❌ Usage: calc permutation <n> <r>")
                    return
                n, r = map(int, values)
                result = self.agent.permutation(n, r)
                print(f"\n🎲 P({n}, {r}) = {result:,}")
            
            elif operation == "factorial":
                if len(values) != 1:
                    print("❌ Usage: calc factorial <n>")
                    return
                n = int(values[0])
                result = self.agent.factorial(n)
                print(f"\n🎲 {n}! = {result:,}")
            
            elif operation == "kinetic":
                if len(values) != 2:
                    print("❌ Usage: calc kinetic <mass> <velocity>")
                    return
                mass, velocity = map(float, values)
                ke = self.agent.kinetic_energy(mass, velocity)
                print(f"\n⚡ Kinetic Energy (m={mass}kg, v={velocity}m/s)")
                print(f"   KE = {ke} J")
            
            elif operation == "potential":
                if len(values) != 2:
                    print("❌ Usage: calc potential <mass> <height>")
                    return
                mass, height = map(float, values)
                pe = self.agent.potential_energy(mass, height)
                print(f"\n⚡ Potential Energy (m={mass}kg, h={height}m)")
                print(f"   PE = {pe:.2f} J")
            
            else:
                print(f"❌ Unknown calculation: {operation}")
                print("Type 'help' to see available calculations")
        
        except ValueError as e:
            print(f"❌ Invalid input: {e}")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    def process_command(self, command):
        """Process user command"""
        parts = command.strip().split()
        if not parts:
            return
        
        cmd = parts[0].lower()
        args = parts[1:]
        
        if cmd in ['quit', 'exit', 'q']:
            self.running = False
            print("\n👋 Goodbye!\n")
        
        elif cmd == 'help':
            self.print_help()
        
        elif cmd == 'clear':
            print("\033[2J\033[H")  # Clear screen
            self.print_header()
        
        elif cmd == 'list':
            self.handle_list(args)
        
        elif cmd == 'show':
            self.handle_show(args)
        
        elif cmd in ['search', 'find']:
            self.handle_search(args)
        
        elif cmd == 'calc':
            self.handle_calc(args)
        
        elif cmd == 'all':
            print(self.agent.list_all_formulas(brief=True))
        
        else:
            print(f"❌ Unknown command: {cmd}")
            print("Type 'help' for available commands")
    
    def run(self):
        """Run the interactive CLI"""
        self.print_header()
        
        while self.running:
            try:
                command = input("math> ").strip()
                if command:
                    self.process_command(command)
                    print()  # Empty line for readability
            
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!\n")
                break
            
            except EOFError:
                print("\n\n👋 Goodbye!\n")
                break
            
            except Exception as e:
                print(f"❌ Error: {e}")


def main():
    """Main entry point"""
    cli = MathAgentCLI()
    cli.run()


if __name__ == "__main__":
    main()
