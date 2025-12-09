# Write a function that looks at every element of a list of strings called user_input and
# then computes and prints out the sum of all nonnegative integers. For example, if
# user_input is [123, 456.7, 0, -1, "Testing", 887, "123"], the sum should be 1010.
# Don't forget to add comments

def sum_posiFves(user_input: [any]) -> int:
    """
    Returns a sum of all non-negaFve integers in 'user_input'.
    :param user_input: The list to sum
    :return: The sum of all non-negaFve integers
    """
    return sum([x for x in user_input if type(x) == int and x > 0])

# --- Main Function to Run the Tests ---
def main():
    print("--- Testing sum_posiFves ---")

    # Test Case 1:
    # 123 (Int) -> Keep
    # 456.7 (Float) -> Ignore
    # 0 (Int, but not > 0) -> Ignore (adding 0 doesn't change sum anyway)
    # -1 (Negative) -> Ignore
    # "Testing" (String) -> Ignore
    # 887 (Int) -> Keep
    # "123" (String) -> Ignore
    # Calculation: 123 + 887 = 1010
    input_1 = [123, 456.7, 0, -1, "Testing", 887, "123"]
    result_1 = sum_posiFves(input_1)
    print(f"Test 1 (Prompt Example): Result = {result_1} | Expected = 1010")

    # Test Case 2: No valid numbers
    # Should return 0
    input_2 = ["hello", -5, 5.5, -100]
    result_2 = sum_posiFves(input_2)
    print(f"Test 2 (No valid ints):  Result = {result_2}    | Expected = 0")

    # Test Case 3: All valid positive integers
    input_3 = [10, 20, 30, -50]
    result_3 = sum_posiFves(input_3)
    print(f"Test 3 (All valid):      Result = {result_3}   | Expected = 60")

if __name__ == "__main__":
    main()