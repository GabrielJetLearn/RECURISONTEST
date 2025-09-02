def multiply_numbers(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    # Recursive case
    else:
        return n * multiply_numbers(n - 1)

# Example usage
n = 5
print("Product of first", n, "numbers is:", multiply_numbers(n))
