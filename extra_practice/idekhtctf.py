# Write a function that takes in an integer n and returns a number with bits 1, 2, 3, 5, 8, 13, 21, ..., n set

def set_fib_bits(n: int) -> int:
    """
    Returns an integer where bits at Fibonacci indices (<= n) are set to 1.
    Sequence: 1, 2, 3, 5, 8, ...
    """
    result = 0

    # Initialize the sequence based on your prompt: 1, 2...
    a = 1
    b = 2

    # Loop as long as the bit index 'a' is within the limit 'n'
    while a <= n:
        # Turn on the bit at position 'a'
        # 1 << a creates a number with only the a-th bit set
        # | (OR) combines it with our running total
        result = result | (1 << a)

        # Calculate the next Fibonacci number
        temp = a + b
        a = b
        b = temp
        # Pythonic shortcut: a, b = b, a + b

    return result


# --- Main Test ---
def main():
    # Test case: n = 6
    # Fibonacci numbers <= 6 are: 1, 2, 3, 5
    # We set bits at indices 1, 2, 3, and 5.
    # Binary layout:
    # Bit: 5 4 3 2 1 0
    # Val: 1 0 1 1 1 0
    # Math: 2^5 + 2^3 + 2^2 + 2^1 = 32 + 8 + 4 + 2 = 46

    n = 6
    output = set_fib_bits(n)

    print(f"Input n: {n}")
    print(f"Result:  {output}")
    print(f"Binary:  {bin(output)}")

    # Verify the math
    expected = (1 << 1) | (1 << 2) | (1 << 3) | (1 << 5)
    print(f"Pass?    {output == expected}")


if __name__ == "__main__":
    main()