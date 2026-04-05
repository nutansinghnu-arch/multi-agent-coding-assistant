**Calculator Class Documentation**
=====================================

### Overview

The `Calculator` class provides a simple implementation of basic arithmetic operations, including addition, subtraction, multiplication, and division.

### Methods

#### `add(self, a: float, b: float) -> float`

Returns the sum of two numbers.

*   **Parameters:**
    *   `a` (float): The first number.
    *   `b` (float): The second number.
*   **Returns:** The sum of `a` and `b`.

#### `subtract(self, a: float, b: float) -> float`

Returns the difference of two numbers.

*   **Parameters:**
    *   `a` (float): The first number.
    *   `b` (float): The second number.
*   **Returns:** The difference of `a` and `b`.

#### `multiply(self, a: float, b: float) -> float`

Returns the product of two numbers.

*   **Parameters:**
    *   `a` (float): The first number.
    *   `b` (float): The second number.
*   **Returns:** The product of `a` and `b`.

#### `divide(self, a: float, b: float) -> float`

Returns the quotient of two numbers, or raises a `ValueError` if division by zero.

*   **Parameters:**
    *   `a` (float): The dividend.
    *   `b` (float): The divisor.
*   **Returns:** The quotient of `a` and `b`.
*   **Raises:** `ValueError` if `b` is zero.

### get_float_input Function Documentation
=============================================

### Overview

The `get_float_input` function gets a float input from the user and validates it.

### Parameters

*   `prompt` (str): The prompt to display to the user.

### Returns

*   `float`: The validated float input from the user.

### Raises

*   `ValueError`: If the user input is not a valid number.

### Example Usage

```python
num = get_float_input("Enter a number: ")
print(num)
```

### main Function Documentation
================================

### Overview

The `main` function runs the calculator.

### Description

The `main` function creates a `Calculator` instance and provides a menu-driven interface for the user to perform arithmetic operations.

### Raises

*   `ValueError`: If the user attempts to divide by zero.
*   `Exception`: If an unexpected error occurs during calculation.

### Example Usage

```python
if __name__ == "__main__":
    main()
```

### Code
```python
class Calculator:
    """A simple calculator class with methods for basic arithmetic operations."""

    def add(self, a: float, b: float) -> float:
        """Return the sum of two numbers."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Return the difference of two numbers."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Return the product of two numbers."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Return the quotient of two numbers, or raise a ValueError if division by zero."""
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        return a / b

def get_float_input(prompt: str) -> float:
    """Get a float input from the user and validate it."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    """The main function that runs the calculator."""
    calculator = Calculator()

    while True:
        print("\nCalculator Menu:")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        while True:
            choice = input("Enter your choice (1-5): ")
            if choice in ['1', '2', '3', '4', '5']:
                break
            else:
                print("Invalid choice. Please try again.")

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break

        try:
            num1 = get_float_input("Enter the first number: ")
            num2 = get_float_input("Enter the second number: ")

            if choice == '1':
                print(f"Result: {calculator.add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {calculator.subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {calculator.multiply(num1, num2)}")
            elif choice == '4':
                try:
                    result = calculator.divide(num1, num2)
                    print(f"Result: {result}")
                except ValueError as e:
                    print(str(e))
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()
```