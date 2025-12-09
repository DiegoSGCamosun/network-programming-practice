#!/usr/bin/python3
# Write a function that takes in a number and prints out the first two bits of that number

# Grab user input:
number = int(input('Give me a number: \n'))

# Transform the number to bits, and print it, just to see how it looks:
print(f"Number in bits: {number:08b}")

# 1. Perform Bitwise AND with 3 (binary 11)
#    Example:
#      1101 (13 in decimal)
#    & 0011 (3 in decimal)
#    ------
#      0001 (result is 1)
val = number & 3

# Store only the last two bits and the firsts two
lsb_val = number & 0b11

# --- MSB Logic ---
# Same as your class code: row = (byte_val >> 4) ... but we shift 6
msb_val = (number >> 6) & 0b11
print('MSB: ', msb_val)
print('LSB: ', lsb_val)
print('val: ',val)