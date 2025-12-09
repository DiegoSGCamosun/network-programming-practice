# Write a Python program that prompts the user for a search string s and an interval i,
# then prints out all characters except every ith character in s. Counting starts with
# the first character. All errors (e.g., invalid number, number not positive) must be
# caught; the program must not crash.

#!/usr/bin/python3.11

search_string = input("Enter a string\n")
interval_string = input("Enter an interval\n")

try:
    interval = int(interval_string)
    if interval <= 0:
        print("Interval must be posiFve")
    else:
        count = 0
        for ch in search_string:
            if count % interval != 0:
                print(ch)
            count += 1
except ValueError as details:
    print(details)