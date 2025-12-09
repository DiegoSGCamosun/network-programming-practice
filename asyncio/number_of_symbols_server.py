# Using asyncio, write a server that listens on port 33333 and accepts a string of text,
# followed by a newline, then returns the number of punctuation symbols (specifically:
# .,:;? ) that were found, to the client. For example:
# echo "a. bc, defgh" | nc localhost 33333
# 2
# echo "...???" | nc localhost 33333
# 6
# echo "Aeiou" | nc localhost 33333
# 0
# Use only asyncio; do not use any other libraries

