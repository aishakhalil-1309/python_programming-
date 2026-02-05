"""
Python Object-Oriented Programming: Classes

This module demonstrates object-oriented programming concepts in Python.
"""


class Dog:
    """A simple class representing a dog."""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        """Initialize a new Dog instance.
        
        Args:
            name: The dog's name
            age: The dog's age in years
        """
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
    
    def bark(self):
        """Make the dog bark."""
        return f"{self.name} says: Woof!"
    
    def description(self):
        """Return a description of the dog."""
        return f"{self.name} is {self.age} years old."
    
    def birthday(self):
        """Celebrate the dog's birthday."""
        self.age += 1
        return f"Happy birthday, {self.name}! You are now {self.age}!"


def demonstrate_basic_class():
    """Demonstrate basic class usage."""
    
    print("=== Basic Class Demo ===\n")
    
    # Creating instances
    dog1 = Dog("Buddy", 3)
    dog2 = Dog("Max", 5)
    
    print("1. Creating instances:")
    print(f"   dog1 = Dog('Buddy', 3)")
    print(f"   dog2 = Dog('Max', 5)")
    
    print("\n2. Accessing attributes:")
    print(f"   dog1.name = '{dog1.name}'")
    print(f"   dog1.age = {dog1.age}")
    print(f"   Dog.species = '{Dog.species}'")
    
    print("\n3. Calling methods:")
    print(f"   dog1.bark() = '{dog1.bark()}'")
    print(f"   dog1.description() = '{dog1.description()}'")
    
    print("\n4. Modifying attributes through methods:")
    print(f"   dog1.birthday() = '{dog1.birthday()}'")


class Animal:
    """Base class for animals."""
    
    def __init__(self, name, species):
        """Initialize an Animal."""
        self.name = name
        self.species = species
    
    def speak(self):
        """Make the animal speak (to be overridden)."""
        return f"{self.name} makes a sound."
    
    def __str__(self):
        """Return string representation."""
        return f"{self.name} ({self.species})"


class Cat(Animal):
    """A cat class that inherits from Animal."""
    
    def __init__(self, name, color):
        """Initialize a Cat."""
        super().__init__(name, "Cat")  # Call parent constructor
        self.color = color
    
    def speak(self):
        """Override the speak method."""
        return f"{self.name} says: Meow!"
    
    def purr(self):
        """Cats can purr."""
        return f"{self.name} is purring..."


class Bird(Animal):
    """A bird class that inherits from Animal."""
    
    def __init__(self, name, can_fly=True):
        """Initialize a Bird."""
        super().__init__(name, "Bird")
        self.can_fly = can_fly
    
    def speak(self):
        """Override the speak method."""
        return f"{self.name} says: Tweet!"
    
    def fly(self):
        """Attempt to fly."""
        if self.can_fly:
            return f"{self.name} is flying!"
        return f"{self.name} cannot fly."


def demonstrate_inheritance():
    """Demonstrate inheritance concepts."""
    
    print("\n=== Inheritance Demo ===\n")
    
    cat = Cat("Whiskers", "orange")
    bird = Bird("Tweety", True)
    penguin = Bird("Pablo", False)
    
    print("1. Creating subclass instances:")
    print(f"   cat = Cat('Whiskers', 'orange')")
    print(f"   bird = Bird('Tweety', True)")
    print(f"   penguin = Bird('Pablo', False)")
    
    print("\n2. Inherited attributes:")
    print(f"   cat.name = '{cat.name}' (from Animal)")
    print(f"   cat.species = '{cat.species}' (from Animal)")
    print(f"   cat.color = '{cat.color}' (unique to Cat)")
    
    print("\n3. Method overriding (polymorphism):")
    animals = [cat, bird, penguin]
    for animal in animals:
        print(f"   {animal.name}.speak() = '{animal.speak()}'")
    
    print("\n4. Subclass-specific methods:")
    print(f"   cat.purr() = '{cat.purr()}'")
    print(f"   bird.fly() = '{bird.fly()}'")
    print(f"   penguin.fly() = '{penguin.fly()}'")


class BankAccount:
    """A class demonstrating encapsulation."""
    
    def __init__(self, owner, initial_balance=0):
        """Initialize a bank account."""
        self.owner = owner
        self._balance = initial_balance  # Protected attribute (convention)
        self.__account_number = self._generate_account_number()  # Private attribute
    
    @staticmethod
    def _generate_account_number():
        """Generate a simple account number."""
        import random
        return f"ACC{random.randint(10000, 99999)}"
    
    @property
    def balance(self):
        """Get the current balance (getter)."""
        return self._balance
    
    @balance.setter
    def balance(self, value):
        """Set the balance with validation (setter)."""
        if value < 0:
            raise ValueError("Balance cannot be negative!")
        self._balance = value
    
    def deposit(self, amount):
        """Deposit money into the account."""
        if amount <= 0:
            return "Deposit amount must be positive!"
        self._balance += amount
        return f"Deposited ${amount}. New balance: ${self._balance}"
    
    def withdraw(self, amount):
        """Withdraw money from the account."""
        if amount <= 0:
            return "Withdrawal amount must be positive!"
        if amount > self._balance:
            return "Insufficient funds!"
        self._balance -= amount
        return f"Withdrew ${amount}. New balance: ${self._balance}"
    
    def __str__(self):
        """Return string representation."""
        return f"Account of {self.owner}: ${self._balance}"


def demonstrate_encapsulation():
    """Demonstrate encapsulation and properties."""
    
    print("\n=== Encapsulation Demo ===\n")
    
    account = BankAccount("Alice", 100)
    
    print("1. Creating a bank account:")
    print(f"   account = BankAccount('Alice', 100)")
    print(f"   {account}")
    
    print("\n2. Using property (getter):")
    print(f"   account.balance = {account.balance}")
    
    print("\n3. Using methods to modify state:")
    print(f"   {account.deposit(50)}")
    print(f"   {account.withdraw(30)}")
    
    print("\n4. Property setter with validation:")
    try:
        account.balance = -100
    except ValueError as e:
        print(f"   Trying to set negative balance: {e}")


class MathUtils:
    """A class demonstrating static and class methods."""
    
    pi = 3.14159
    
    @staticmethod
    def add(a, b):
        """Add two numbers (static method)."""
        return a + b
    
    @staticmethod
    def is_even(n):
        """Check if a number is even (static method)."""
        return n % 2 == 0
    
    @classmethod
    def circle_area(cls, radius):
        """Calculate circle area using class attribute (class method)."""
        return cls.pi * radius ** 2
    
    @classmethod
    def set_pi_precision(cls, precision):
        """Set pi precision (class method modifying class state)."""
        import math
        cls.pi = round(math.pi, precision)


def demonstrate_static_class_methods():
    """Demonstrate static and class methods."""
    
    print("\n=== Static and Class Methods Demo ===\n")
    
    print("1. Static methods (no access to self or cls):")
    print(f"   MathUtils.add(5, 3) = {MathUtils.add(5, 3)}")
    print(f"   MathUtils.is_even(4) = {MathUtils.is_even(4)}")
    print(f"   MathUtils.is_even(7) = {MathUtils.is_even(7)}")
    
    print("\n2. Class methods (access to cls):")
    print(f"   MathUtils.pi = {MathUtils.pi}")
    print(f"   MathUtils.circle_area(5) = {MathUtils.circle_area(5):.2f}")
    
    print("\n3. Class method modifying class state:")
    MathUtils.set_pi_precision(10)
    print(f"   After set_pi_precision(10): MathUtils.pi = {MathUtils.pi}")
    print(f"   MathUtils.circle_area(5) = {MathUtils.circle_area(5):.6f}")


if __name__ == "__main__":
    demonstrate_basic_class()
    demonstrate_inheritance()
    demonstrate_encapsulation()
    demonstrate_static_class_methods()
    
    print("\n" + "=" * 40)
    print("End of OOP Demo")
    print("=" * 40)
