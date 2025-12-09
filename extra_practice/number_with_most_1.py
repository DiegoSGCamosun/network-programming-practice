# Write a function that takes in a list of numbers and prints out the number with the most 1s

def most_ones(lst: list[int]) -> None:
    """
    Finds and prints the number in the list with the most '1' bits.
    """
    if not lst:
        return

    winner = lst[0]
    max_ones = -1

    for num in lst:
        # Count how many 1s are in the binary representation
        # bin(7) -> '0b111' -> count is 3

        current_count = bin(num).count('1')
        print(bin(current_count))
        print(f'{current_count:08b}')

        # If this number has more 1s than our current best, update the winner
        if current_count > max_ones:
            max_ones = current_count
            winner = num

    print(winner)


# --- Main Test ---
def main():
    # Test 1: Size vs Bit Count
    # 8 is '1000' (1 bit)
    # 7 is '0111' (3 bits) -> Winner should be 7
    # 10 is '1010' (2 bits)
    print("Test 1 (List: [8, 7, 10]) - Expected: 7")
    most_ones([8, 7, 10])

    print("-" * 20)

    # Test 2: Larger numbers
    # 255 is '11111111' (8 bits) -> Winner
    # 256 is '100000000' (1 bit)
    print("Test 2 (List: [255, 256]) - Expected: 255")
    most_ones([255, 256])


if __name__ == "__main__":
    main()