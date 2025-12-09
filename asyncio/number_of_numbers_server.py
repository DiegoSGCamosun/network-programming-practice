# Using asyncio, write a server that listens on port 22222 and accepts a string of text,
# followed by a newline, then returns the number of digits found in that string to the
# client. For example:
# echo "abcde" | nc localhost 22222
# 0
# echo "ics226" | nc localhost 22222
# 3
# Do not pack any numbers; use only strings. Use only asyncio; do not use any other
# libraries.

