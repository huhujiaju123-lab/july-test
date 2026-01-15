def calculate_sum(numbers):
    """Calculate the sum of a list of numbers."""
    # Input validation
    if not isinstance(numbers, (list, tuple)):
        raise TypeError("Input must be a list or tuple of numbers")

    if not numbers:
        return 0

    total = 0
    for num in numbers:
        if not isinstance(num, (int, float)):
            raise TypeError(f"All elements must be numbers, got {type(num).__name__}")
        total += num
    return total


def main():
    numbers = [1, 2, 3, 4, 5]
    result = calculate_sum(numbers)
    print(f"The sum is: {result}")


if __name__ == "__main__":
    main()
