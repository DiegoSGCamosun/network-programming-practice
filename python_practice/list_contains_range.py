# Write a function that takes in a list of integers and returns True if the list contains all integers
# in the range of [1...size of the list), False otherwise. So [4, 3, 2, 6, 5, 1] returns True because
# 1, 2, 3, 4, 5, 6 are all present exactly once, but [4, 3, 2, 7, 5, 1] returns False because 6 is
# missing, and [4, 3, 2, 5, 1, 1] returns false because 1 is present twice

def unique_range(lst: [int]) -> bool:
    """
    Checks to make sure only [1...len(lst)) are in 'lst'.
    :param lst: The list to check
    :return: True if list only contains 1...len(lst), False otherwise
    """
    lst_len = len(lst)
    if lst_len == 0:
        return True
    nums = {}
    for x in lst:
        nums[x] = nums.get(x, 0) + 1 # alternative: Could return False if nums[x] becomes > 1

    for i in range(1, lst_len + 1):
        if nums.get(i, 0) != 1:
            return False
    return True
    # It is also possible to sort the keys and values, reducing the length of the code, but that means
    # his funcFon will become O(n log n) instead of O(n)

# --- Main Function to Run the Tests ---
def main():
    print("--- Testing unique_range ---")

    # Test Case 1: The "Happy Path"
    # List has length 6. Contains 1, 2, 3, 4, 5, 6.
    lst_1 = [4, 3, 2, 6, 5, 1]
    result_1 = unique_range(lst_1)
    print(f"Test 1 (Valid 1..6):    {result_1}  | Expected = True")

    # Test Case 2: Missing number / Out of bounds
    # Length is 6. Missing 6. Contains 7 (which is out of bounds).
    lst_2 = [4, 3, 2, 7, 5, 1]
    result_2 = unique_range(lst_2)
    print(f"Test 2 (Has 7, misses 6): {result_2} | Expected = False")

    # Test Case 3: Duplicate numbers
    # Length is 6. 1 appears twice. 6 is missing.
    lst_3 = [4, 3, 2, 5, 1, 1]
    result_3 = unique_range(lst_3)
    print(f"Test 3 (Duplicate 1s):  {result_3} | Expected = False")

    # Test Case 4: Empty list
    # Should be True based on your logic (0 to 0 is valid empty set)
    lst_4 = []
    result_4 = unique_range(lst_4)
    print(f"Test 4 (Empty List):    {result_4}  | Expected = True")

if __name__ == "__main__":
    main()