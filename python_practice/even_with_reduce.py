# Using reduce, write a function that takes a list of integers and returns the number of even
# integers in it.

from functools import reduce

def num_evens(lst: [[int]]) -> int:
    """
    Counts the number of even integers in 'lst'.
    :param lst: The list to check
    :return: The number of even integers
    # x is the Accumulator (the running count)
    # y is the Current Item (the number from the list)
    # 0 is the Initializer (x starts at 0)
    """
    return reduce(lambda x, y: x if y % 2 == 1 else x + 1, lst, 0)

# --- Main Function to Run the Tests ---
def main():
    print("--- Testing num_evens (Reduce Version) ---")

    # Test Case 1: Mixed numbers
    # Evens are: 2, 4, 6 (Total 3)
    lst_1 = [1, 2, 3, 4, 5, 6]
    result_1 = num_evens(lst_1)
    print(f"Test 1 (Mixed):    Result = {result_1} | Expected = 3")

    # Test Case 2: All Odd numbers
    # Evens: None (Total 0)
    lst_2 = [1, 3, 5, 7, 9]
    result_2 = num_evens(lst_2)
    print(f"Test 2 (All Odds): Result = {result_2} | Expected = 0")

    # Test Case 3: All Even numbers
    # Evens: 10, 20, 30 (Total 3)
    lst_3 = [10, 20, 30]
    result_3 = num_evens(lst_3)
    print(f"Test 3 (All Evens): Result = {result_3} | Expected = 3")

    # Test Case 4: Empty List
    # Should return the initializer value (0)
    lst_4 = []
    result_4 = num_evens(lst_4)
    print(f"Test 4 (Empty):    Result = {result_4} | Expected = 0")

if __name__ == "__main__":
    main()