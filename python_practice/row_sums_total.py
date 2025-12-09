# Write a function that, given an Integer called total and a 2D list called square,
# checks whether or not each row of the array sums up to total. The function returns
# an empty dictionary if and only if each row sums up to total. For example, assuming
# total is 15 and the 2D list is
# 8 1 6
# 3 5 7
# 4 9 2,
# each row adds up to 15, so an empty dictionary is returned. In case of one or more
# rows do not add up to total, the function returns a dictionary of errors that were
# encountered. For example, assuming a total of 15 and a 2D list of
# 8 0 6
# 3 5 7
# 5 9 2,
# the function returns {"Row 0": 14, "Row 2": 16 }. Assume the 2D list is indeed
# square. Don't forget to add comments.

def check_total(total: int, square: [[int]]) -> {str: int}:
    """
    Check each row to ensure it sums up to 'total'.
    :param total: The target sum
    :param square: The 2D list to check
    :return: A dicFonary of all rows that did not sum up to 'total'.
    The key is of form 'Row i' and the value is the sum of row i
    """
    result = {}
    for i in range(len(square)):
        row_sum = sum(square[i])
        if row_sum != total:
            result[f'Row {i}'] = row_sum
    return result


# --- Main Function to Run the Tests ---
def main():
    print("--- Testing check_total ---")

    # Test Case 1: The "Perfect" Case (Magic Square)
    # All rows add up to 15. Should return empty dictionary {}.
    total_1 = 15
    square_1 = [
        [8, 1, 6],  # Sums to 15
        [3, 5, 7],  # Sums to 15
        [4, 9, 2]  # Sums to 15
    ]
    result_1 = check_total(total_1, square_1)
    print(f"Test 1 (Perfect): {result_1} | {'PASS' if result_1 == {} else 'FAIL'}")

    # Test Case 2: The "Error" Case
    # Row 0 sums to 14, Row 2 sums to 16. Row 1 is correct.
    total_2 = 15
    square_2 = [
        [8, 0, 6],  # Sums to 14 (Error)
        [3, 5, 7],  # Sums to 15 (Correct)
        [5, 9, 2]  # Sums to 16 (Error)
    ]
    expected_2 = {"Row 0": 14, "Row 2": 16}
    result_2 = check_total(total_2, square_2)

    print(f"Test 2 (Errors):  {result_2}")
    if result_2 == expected_2:
        print("Verdict: PASS")
    else:
        print(f"Verdict: FAIL (Expected {expected_2})")


if __name__ == "__main__":
    main()