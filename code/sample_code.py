def divide(a, b):
    """
    Divide two numbers with error handling for division by zero.
    
    Args:
        a: The dividend
        b: The divisor
    
    Returns:
        The result of a / b
    
    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero. The divisor 'b' must be non-zero.")
    return a / b

# Example usage with error handling
try:
    result = divide(10, 0)
    print(f"Result: {result}")
except ValueError as e:
    print(f"Error: {e}")

# Example with valid division
try:
    result = divide(10, 2)
    print(f"Result: {result}")
except ValueError as e:
    print(f"Error: {e}")
