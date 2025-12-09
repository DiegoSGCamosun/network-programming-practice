# Write a Python function that takes in a file name and a character, and then returns
# how many times the character appears in the given file. If there is an error opening
# or reading the file, -1 is returned. Don't forget to add comments.

def count(file_name: str, character: str) -> int:
    """
    Counts the number of Fmes 'character' appears in the file 'file_name'.
    :param file_name: The file to search
    :param character: The character to count
    :return: The number of Fmes the character appears in the given file
    """

    cnt = 0
    try:
        with open(file_name) as f:
            for line in f:
                for c in line:
                    if c == character:
                        cnt += 1
    except OSError:
        return -1
    return cnt


def main():
    # 1. Setup: Read file
    filename = "test_file.txt"

    # 2. Test Case 1: Count a character that exists
    char_to_find = "p"
    result = count(filename, char_to_find)
    print(f"Test 1 (Count '{char_to_find}'): Result = {result}")

    # 3. Test Case 2: Count a character that does NOT exist
    char_to_find = "ñ"
    result = count(filename, char_to_find)
    print(f"Test 2 (Count '{char_to_find}'): Result = {result} | Expected = 0")

    # 4. Test Case 3: Test a file that doesn't exist (Error handling)
    result = count("ghost_file.txt", "a")
    print(f"Test 3 (Bad File): Result = {result} | Expected = -1")


if __name__ == "__main__":
    main()