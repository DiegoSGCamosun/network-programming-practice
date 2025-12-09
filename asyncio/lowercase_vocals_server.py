# Using asyncio, write a server that listens on port 11111 and accepts a string of text,
# followed by a newline, then returns 'OK' to the client if the string contains only
# lower-case vowels, 'NO' otherwise. For example:
# echo "abcde" | nc localhost 11111
# NO
# echo "aeiou" | nc localhost 11111
# OK
# echo "Aeiou" | nc localhost 11111
# NO
# Use only asyncio; do not use any other libraries

