# Write a function that takes in a number and prints out how often the pattern "10" appears in that number

def count_pattern_10(n: int) -> None:
    """
    Counts how many times the binary pattern '10' appears in n.
    """
    count = 0
    temp_n = n

    # Loop as long as we have bits left to check
    while temp_n > 0:
        # 1. Mask the last two bits using & 3 (binary 11)
        # 2. Check if those two bits equal 2 (binary 10)
        if (temp_n & 3) == 2:
            count += 1

        # Shift everything to the right by 1 to check the next position
        temp_n = temp_n >> 1

    print(count)


# --- Main Test ---
def main():
    # Example 1: Number 10 is binary '1010'
    # It contains "10" twice.
    print("Testing 10 (binary 1010):")
    count_pattern_10(10)

    # Example 2: Number 6 is binary '110'
    # It contains "10" once (at the very end).
    print("Testing 6 (binary 110):")
    count_pattern_10(6)

    # Example 3: Number 5 is binary '101'
    # It contains "10" once (at the start).
    print("Testing 5 (binary 101):")
    count_pattern_10(5)


if __name__ == "__main__":
    main()