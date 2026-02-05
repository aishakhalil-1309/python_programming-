"""
Python Functions

This module demonstrates how to define and use functions in Python.
"""


def demonstrate_basic_functions():
    """Demonstrate basic function definitions."""
    
    print("=== Basic Functions Demo ===\n")
    
    # Simple function with no parameters
    def greet():
        """A simple greeting function."""
        print("   Hello, World!")
    
    print("1. Function with no parameters:")
    greet()
    
    # Function with parameters
    def greet_person(name):
        """Greet a specific person."""
        print(f"   Hello, {name}!")
    
    print("\n2. Function with parameters:")
    greet_person("Alice")
    greet_person("Bob")
    
    # Function with return value
    def add(a, b):
        """Add two numbers and return the result."""
        return a + b
    
    print("\n3. Function with return value:")
    result = add(5, 3)
    print(f"   add(5, 3) = {result}")


def demonstrate_default_parameters():
    """Demonstrate functions with default parameter values."""
    
    print("\n=== Default Parameters Demo ===\n")
    
    def greet(name, greeting="Hello"):
        """Greet with a customizable greeting."""
        return f"{greeting}, {name}!"
    
    print("1. Using default parameter:")
    print(f"   greet('Alice') = '{greet('Alice')}'")
    
    print("\n2. Overriding default parameter:")
    print(f"   greet('Bob', 'Hi') = '{greet('Bob', 'Hi')}'")
    
    # Function with multiple default parameters
    def create_profile(name, age=0, city="Unknown"):
        """Create a user profile."""
        return f"Name: {name}, Age: {age}, City: {city}"
    
    print("\n3. Multiple default parameters:")
    print(f"   {create_profile('Alice')}")
    print(f"   {create_profile('Bob', 25)}")
    print(f"   {create_profile('Charlie', 30, 'New York')}")


def demonstrate_args_kwargs():
    """Demonstrate *args and **kwargs."""
    
    print("\n=== *args and **kwargs Demo ===\n")
    
    # *args - variable number of positional arguments
    def sum_all(*args):
        """Sum any number of arguments."""
        total = sum(args)
        return total
    
    print("1. Using *args (variable positional arguments):")
    print(f"   sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
    print(f"   sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")
    
    # **kwargs - variable number of keyword arguments
    def print_info(**kwargs):
        """Print any keyword arguments passed."""
        info_parts = []
        for key, value in kwargs.items():
            info_parts.append(f"{key}={value}")
        return ", ".join(info_parts)
    
    print("\n2. Using **kwargs (variable keyword arguments):")
    result = print_info(name="Alice", age=25, city="Boston")
    print(f"   print_info(name='Alice', age=25, city='Boston'):")
    print(f"   {result}")
    
    # Combining *args and **kwargs
    def flexible_function(*args, **kwargs):
        """A function that accepts any arguments."""
        return f"args: {args}, kwargs: {kwargs}"
    
    print("\n3. Combining *args and **kwargs:")
    result = flexible_function(1, 2, 3, name="Alice", active=True)
    print(f"   flexible_function(1, 2, 3, name='Alice', active=True):")
    print(f"   {result}")


def demonstrate_lambda_functions():
    """Demonstrate lambda (anonymous) functions."""
    
    print("\n=== Lambda Functions Demo ===\n")
    
    # Basic lambda function
    square = lambda x: x ** 2
    print("1. Basic lambda function:")
    print(f"   square = lambda x: x ** 2")
    print(f"   square(5) = {square(5)}")
    
    # Lambda with multiple parameters
    add = lambda a, b: a + b
    print("\n2. Lambda with multiple parameters:")
    print(f"   add = lambda a, b: a + b")
    print(f"   add(3, 4) = {add(3, 4)}")
    
    # Lambda with sorted
    print("\n3. Lambda with sorted():")
    students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
    sorted_by_grade = sorted(students, key=lambda x: x[1], reverse=True)
    print(f"   Original: {students}")
    print(f"   Sorted by grade (descending): {sorted_by_grade}")


def demonstrate_higher_order_functions():
    """Demonstrate map, filter, and reduce."""
    
    print("\n=== Higher-Order Functions Demo ===\n")
    
    numbers = [1, 2, 3, 4, 5]
    
    # map - apply function to each element
    print("1. map() - apply function to each element:")
    print(f"   numbers = {numbers}")
    squared = list(map(lambda x: x ** 2, numbers))
    print(f"   Squared: {squared}")
    
    # filter - filter elements based on condition
    print("\n2. filter() - filter elements:")
    print(f"   numbers = {numbers}")
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"   Even numbers: {evens}")
    
    # Using functools.reduce
    from functools import reduce
    print("\n3. reduce() - reduce to single value:")
    print(f"   numbers = {numbers}")
    product = reduce(lambda a, b: a * b, numbers)
    print(f"   Product of all: {product}")


def demonstrate_recursion():
    """Demonstrate recursive functions."""
    
    print("\n=== Recursion Demo ===\n")
    
    # Factorial using recursion
    def factorial(n):
        """Calculate factorial recursively."""
        if n <= 1:
            return 1
        return n * factorial(n - 1)
    
    print("1. Factorial (recursive):")
    for i in range(1, 6):
        print(f"   factorial({i}) = {factorial(i)}")
    
    # Fibonacci using recursion
    def fibonacci(n):
        """Calculate nth Fibonacci number."""
        if n <= 1:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    
    print("\n2. Fibonacci sequence (first 10 numbers):")
    fib_sequence = [fibonacci(i) for i in range(10)]
    print(f"   {fib_sequence}")


if __name__ == "__main__":
    demonstrate_basic_functions()
    demonstrate_default_parameters()
    demonstrate_args_kwargs()
    demonstrate_lambda_functions()
    demonstrate_higher_order_functions()
    demonstrate_recursion()
    
    print("\n" + "=" * 40)
    print("End of Functions Demo")
    print("=" * 40)
