# Write a Python function that takes in a list of strings and an integer n, and returns
# the list of strings, except that any string longer than n is truncated to size n. If n is
# not positive, the function returns an empty list. Don't forget to add comments. Do
# not use maps or list comprehensions.

def limit_length(lst: [str], n: int) -> [str]:
    """
    Returns the given list, with each element trimmed down to length 'n', if needed.
    :param lst: The list whose elements may need to be trimmed
    :param n: The maximum list size
    :return: The original list, except that elements longer than 'n' are trimmed down to the first 'n'
    characters
    """
    new_lst = []
    if n < 1:
        return new_lst
    for i in lst:
        if n < len(lst):
            new_lst.append(i[:n])
        else:
            new_lst.append(i)
    return new_lst

# --- Main Function to Run the Tests ---
def main():
    print("--- Testing limit_length ---")

    # Test Case 1: Standard usage
    # Words longer than 3 should be cut, shorter words stay the same.
    my_list = ["apple", "banana", "kiwi", "hi"]
    n = 3
    result = limit_length(my_list, n)
    expected = ["app", "ban", "kiw", "hi"]
    print(f"Test 1 (Truncate to 3): {result} | {'PASS' if result == expected else 'FAIL'}")

    # Test Case 2: n is larger than any string
    # Nothing should change.
    my_list_2 = ["one", "two"]
    n_2 = 10
    result_2 = limit_length(my_list_2, n_2)
    print(f"Test 2 (n is large):    {result_2} | {'PASS' if result_2 == my_list_2 else 'FAIL'}")

    # Test Case 3: n is negative or zero
    # Should return an empty list.
    my_list_3 = ["data", "science"]
    result_3 = limit_length(my_list_3, 0)
    print(f"Test 3 (n is zero):     {result_3}      | {'PASS' if result_3 == [] else 'FAIL'}")

if __name__ == "__main__":
    main()