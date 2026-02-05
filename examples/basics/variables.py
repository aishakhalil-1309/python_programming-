"""
Python Basics: Variables and Data Types

This module demonstrates the fundamental concepts of variables
and data types in Python.
"""


def demonstrate_variables():
    """Demonstrate different variable types in Python."""
    
    # String - text data
    name = "Alice"
    greeting = 'Hello, World!'
    
    # Integer - whole numbers
    age = 25
    year = 2024
    
    # Float - decimal numbers
    height = 5.8
    pi = 3.14159
    
    # Boolean - True or False
    is_student = True
    has_graduated = False
    
    # None - represents absence of value
    middle_name = None
    
    print("=== Variables and Data Types Demo ===\n")
    
    print(f"String examples:")
    print(f"  name = '{name}' (type: {type(name).__name__})")
    print(f"  greeting = '{greeting}' (type: {type(greeting).__name__})")
    
    print(f"\nInteger examples:")
    print(f"  age = {age} (type: {type(age).__name__})")
    print(f"  year = {year} (type: {type(year).__name__})")
    
    print(f"\nFloat examples:")
    print(f"  height = {height} (type: {type(height).__name__})")
    print(f"  pi = {pi} (type: {type(pi).__name__})")
    
    print(f"\nBoolean examples:")
    print(f"  is_student = {is_student} (type: {type(is_student).__name__})")
    print(f"  has_graduated = {has_graduated} (type: {type(has_graduated).__name__})")
    
    print(f"\nNone example:")
    print(f"  middle_name = {middle_name} (type: {type(middle_name).__name__})")


def demonstrate_collections():
    """Demonstrate collection data types."""
    
    # List - ordered, mutable collection
    fruits = ["apple", "banana", "cherry"]
    
    # Tuple - ordered, immutable collection
    coordinates = (10, 20)
    
    # Dictionary - key-value pairs
    person = {
        "name": "Bob",
        "age": 30,
        "city": "New York"
    }
    
    # Set - unordered collection of unique items
    unique_numbers = {1, 2, 3, 3, 4}  # Duplicates are removed
    
    print("\n=== Collection Types Demo ===\n")
    
    print(f"List example:")
    print(f"  fruits = {fruits}")
    print(f"  Accessing first item: fruits[0] = '{fruits[0]}'")
    
    print(f"\nTuple example:")
    print(f"  coordinates = {coordinates}")
    print(f"  Accessing x: coordinates[0] = {coordinates[0]}")
    
    print(f"\nDictionary example:")
    print(f"  person = {person}")
    print(f"  Accessing name: person['name'] = '{person['name']}'")
    
    print(f"\nSet example:")
    print(f"  unique_numbers = {unique_numbers}")


def demonstrate_type_conversion():
    """Demonstrate type conversion between data types."""
    
    print("\n=== Type Conversion Demo ===\n")
    
    # String to Integer
    str_num = "42"
    int_num = int(str_num)
    print(f"String to Integer: '{str_num}' -> {int_num}")
    
    # Integer to String
    num = 100
    str_val = str(num)
    print(f"Integer to String: {num} -> '{str_val}'")
    
    # Float to Integer (truncates decimal)
    float_num = 3.7
    int_from_float = int(float_num)
    print(f"Float to Integer: {float_num} -> {int_from_float}")
    
    # Integer to Float
    int_val = 5
    float_from_int = float(int_val)
    print(f"Integer to Float: {int_val} -> {float_from_int}")


if __name__ == "__main__":
    demonstrate_variables()
    demonstrate_collections()
    demonstrate_type_conversion()
    
    print("\n" + "=" * 40)
    print("End of Variables Demo")
    print("=" * 40)
