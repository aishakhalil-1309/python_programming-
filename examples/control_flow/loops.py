"""
Python Control Flow: Loops

This module demonstrates different types of loops in Python.
"""


def demonstrate_for_loop():
    """Demonstrate for loop usage."""
    
    print("=== For Loop Demo ===\n")
    
    # Basic for loop with a list
    print("1. Iterating over a list:")
    colors = ["red", "green", "blue"]
    for color in colors:
        print(f"   Color: {color}")
    
    # For loop with range
    print("\n2. Using range():")
    print("   Counting from 1 to 5:")
    for i in range(1, 6):
        print(f"   Number: {i}")
    
    # For loop with enumerate
    print("\n3. Using enumerate() for index and value:")
    fruits = ["apple", "banana", "cherry"]
    for index, fruit in enumerate(fruits):
        print(f"   Index {index}: {fruit}")
    
    # For loop with dictionary
    print("\n4. Iterating over a dictionary:")
    person = {"name": "Alice", "age": 25, "city": "Boston"}
    for key, value in person.items():
        print(f"   {key}: {value}")


def demonstrate_while_loop():
    """Demonstrate while loop usage."""
    
    print("\n=== While Loop Demo ===\n")
    
    # Basic while loop
    print("1. Basic while loop (counting down):")
    count = 5
    while count > 0:
        print(f"   Count: {count}")
        count -= 1
    print("   Liftoff!")
    
    # While loop with condition
    print("\n2. While loop with condition:")
    total = 0
    num = 1
    while total < 10:
        total += num
        print(f"   Added {num}, total is now {total}")
        num += 1


def demonstrate_loop_control():
    """Demonstrate break, continue, and else with loops."""
    
    print("\n=== Loop Control Statements Demo ===\n")
    
    # Using break
    print("1. Using 'break' to exit early:")
    for i in range(1, 10):
        if i == 5:
            print(f"   Found 5! Breaking out of loop.")
            break
        print(f"   Number: {i}")
    
    # Using continue
    print("\n2. Using 'continue' to skip iterations:")
    print("   Printing only odd numbers from 1-10:")
    for i in range(1, 11):
        if i % 2 == 0:  # Skip even numbers
            continue
        print(f"   Odd number: {i}")
    
    # Using else with for loop
    print("\n3. Using 'else' with for loop:")
    print("   Searching for number 3 in [1, 2, 4, 5]:")
    numbers = [1, 2, 4, 5]
    for num in numbers:
        if num == 3:
            print("   Found 3!")
            break
    else:
        print("   3 was not found in the list.")


def demonstrate_nested_loops():
    """Demonstrate nested loops."""
    
    print("\n=== Nested Loops Demo ===\n")
    
    print("1. Multiplication table (3x3):")
    for i in range(1, 4):
        for j in range(1, 4):
            result = i * j
            print(f"   {i} x {j} = {result}")
        print()  # Empty line after each row
    
    # Creating a simple pattern
    print("2. Creating a triangle pattern:")
    rows = 5
    for i in range(1, rows + 1):
        print("   " + "*" * i)


def demonstrate_list_comprehension():
    """Demonstrate list comprehension as a compact loop."""
    
    print("\n=== List Comprehension Demo ===\n")
    
    # Basic list comprehension
    print("1. Basic list comprehension:")
    squares = [x**2 for x in range(1, 6)]
    print(f"   Squares of 1-5: {squares}")
    
    # List comprehension with condition
    print("\n2. With condition (even numbers only):")
    evens = [x for x in range(1, 11) if x % 2 == 0]
    print(f"   Even numbers 1-10: {evens}")
    
    # List comprehension with transformation
    print("\n3. String transformation:")
    words = ["hello", "world", "python"]
    uppercase = [word.upper() for word in words]
    print(f"   Original: {words}")
    print(f"   Uppercase: {uppercase}")


if __name__ == "__main__":
    demonstrate_for_loop()
    demonstrate_while_loop()
    demonstrate_loop_control()
    demonstrate_nested_loops()
    demonstrate_list_comprehension()
    
    print("\n" + "=" * 40)
    print("End of Loops Demo")
    print("=" * 40)
