# Write a function that takes in a number and prints out the number of non-zero bits in that number

def count_bits(n: int) -> None:
    """
    Counts and prints the number of '1' bits in the integer n.
    """
    count = 0
    # We loop until the number becomes 0 (all bits are gone)
    temp_n = n
    while temp_n > 0:
        # Check if the last bit is a 1
        if temp_n & 1 == 1:
            count += 1

        # Shift the number to the right by 1 bit (divide by 2)
        # 1011 (11) -> 0101 (5)
        temp_n = temp_n >> 1

    print(count)


# --- Main Test ---
def main():
    # 11 in binary is 1011 (Three 1s)
    print("Testing 11 (Expected: 3):")
    count_bits(11)

    # 16 in binary is 10000 (One 1)
    print("Testing 16 (Expected: 1):")
    count_bits(16)


if __name__ == "__main__":
    main()