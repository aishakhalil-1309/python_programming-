"""
Python Control Flow: Conditionals

This module demonstrates conditional statements in Python.
"""


def demonstrate_if_else():
    """Demonstrate basic if-else statements."""
    
    print("=== If-Else Demo ===\n")
    
    # Basic if statement
    age = 20
    print(f"1. Basic if statement (age = {age}):")
    if age >= 18:
        print("   You are an adult.")
    
    # If-else statement
    temperature = 15
    print(f"\n2. If-else statement (temperature = {temperature}):")
    if temperature > 25:
        print("   It's hot outside!")
    else:
        print("   It's not that hot.")
    
    # If-elif-else statement
    score = 85
    print(f"\n3. If-elif-else statement (score = {score}):")
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print(f"   Your grade is: {grade}")


def demonstrate_comparison_operators():
    """Demonstrate comparison operators used in conditions."""
    
    print("\n=== Comparison Operators Demo ===\n")
    
    a = 10
    b = 20
    
    print(f"Given a = {a} and b = {b}:")
    print(f"   a == b (equal): {a == b}")
    print(f"   a != b (not equal): {a != b}")
    print(f"   a < b (less than): {a < b}")
    print(f"   a > b (greater than): {a > b}")
    print(f"   a <= b (less than or equal): {a <= b}")
    print(f"   a >= b (greater than or equal): {a >= b}")


def demonstrate_logical_operators():
    """Demonstrate logical operators in conditions."""
    
    print("\n=== Logical Operators Demo ===\n")
    
    age = 25
    has_license = True
    is_insured = False
    
    print(f"Given: age = {age}, has_license = {has_license}, is_insured = {is_insured}")
    
    # AND operator
    print("\n1. AND operator:")
    if age >= 18 and has_license:
        print("   You can drive (age >= 18 AND has license).")
    
    # OR operator
    print("\n2. OR operator:")
    if has_license or is_insured:
        print("   You have either a license OR insurance (or both).")
    
    # NOT operator
    print("\n3. NOT operator:")
    if not is_insured:
        print("   You are NOT insured.")
    
    # Combined operators
    print("\n4. Combined operators:")
    if (age >= 18 and has_license) and not is_insured:
        print("   You can drive but you need insurance!")


def demonstrate_membership_operators():
    """Demonstrate membership operators (in, not in)."""
    
    print("\n=== Membership Operators Demo ===\n")
    
    fruits = ["apple", "banana", "cherry"]
    
    # in operator
    print(f"fruits = {fruits}")
    
    search = "banana"
    if search in fruits:
        print(f"   '{search}' is in the fruits list.")
    
    # not in operator
    search = "grape"
    if search not in fruits:
        print(f"   '{search}' is NOT in the fruits list.")
    
    # With strings
    message = "Hello, Python!"
    print(f"\nmessage = '{message}'")
    if "Python" in message:
        print("   'Python' is in the message.")


def demonstrate_ternary_operator():
    """Demonstrate the ternary conditional operator."""
    
    print("\n=== Ternary Operator Demo ===\n")
    
    # Ternary operator (conditional expression)
    age = 20
    status = "adult" if age >= 18 else "minor"
    print(f"age = {age}")
    print(f"status = 'adult' if age >= 18 else 'minor'")
    print(f"Result: status = '{status}'")
    
    # Another example
    number = 7
    parity = "even" if number % 2 == 0 else "odd"
    print(f"\nnumber = {number}")
    print(f"parity = 'even' if number % 2 == 0 else 'odd'")
    print(f"Result: parity = '{parity}'")


def demonstrate_match_case():
    """Demonstrate match-case statement (Python 3.10+)."""
    
    print("\n=== Match-Case Demo (Python 3.10+) ===\n")
    
    def get_day_type(day):
        """Determine if a day is a weekday or weekend."""
        match day.lower():
            case "saturday" | "sunday":
                return "Weekend"
            case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
                return "Weekday"
            case _:
                return "Invalid day"
    
    days = ["Monday", "Saturday", "Wednesday", "Sunday", "Funday"]
    for day in days:
        result = get_day_type(day)
        print(f"   {day}: {result}")


if __name__ == "__main__":
    demonstrate_if_else()
    demonstrate_comparison_operators()
    demonstrate_logical_operators()
    demonstrate_membership_operators()
    demonstrate_ternary_operator()
    demonstrate_match_case()
    
    print("\n" + "=" * 40)
    print("End of Conditionals Demo")
    print("=" * 40)
