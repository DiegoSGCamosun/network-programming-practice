def limit_length(lst: [str], n: int) -> [str]:
    """
    Returns the given list, with each element trimmed down to length 'n', if needed.
    :param lst: The list whose elements may need to be trimmed
    :param n: The maximum list size
    :return: The original list, except that elements longer than 'n' are trimmed down to the first 'n'
    characters
    """
    return [line[:n] for line in lst if 1 <= n]


# --- Main Function to Run the Tests ---
def main():
    print("--- Testing limit_length (List Comprehension) ---")

    # Test Case 1: Standard usage
    # Words are trimmed to 3 characters
    my_list = ["apple", "banana", "kiwi", "hi"]
    n = 3
    result = limit_length(my_list, n)
    expected = ["app", "ban", "kiw", "hi"]
    print(f"Test 1 (Truncate to 3): {result} | {'PASS' if result == expected else 'FAIL'}")

    # Test Case 2: n is larger than any string
    # Slicing [:10] is safe, it just returns the whole word
    my_list_2 = ["one", "two"]
    n_2 = 10
    result_2 = limit_length(my_list_2, n_2)
    print(f"Test 2 (n is large):    {result_2} | {'PASS' if result_2 == my_list_2 else 'FAIL'}")

    # Test Case 3: n is negative or zero
    # The 'if 1 <= n' part ensures this returns an empty list
    my_list_3 = ["data", "science"]
    result_3 = limit_length(my_list_3, 0)
    print(f"Test 3 (n is zero):     {result_3}      | {'PASS' if result_3 == [] else 'FAIL'}")

if __name__ == "__main__":
    main()