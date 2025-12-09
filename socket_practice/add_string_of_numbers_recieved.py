# Write a Python program that receives a string of numbers (separated by spaces),
# over a network via port 24680, adds the numbers together, then returns the result
# plus a newline to the sender. If an error occurs due to an invalid number, the string
# "Error\n" must be returned to the sender instead. For example, the command
# echo "10 20 30 40" | nc localhost 24680
# returns the string '100\n' and the command
# echo "10 20 30 40 abc" | nc localhost 24680
# returns the string 'Error\n'
# Ignore networking errors. For purposes of this question, avoid handling the case
# where recv won't return the entire transmitted string.
# Hints:
# If s is '1 2 3 4', then s.split(' ') returns the list ['1', '2', '3', '4'].
# If d contains data that was received via the network, use d.decode() to convert it to
# a regular string.
# To transmit a regular string r via the network, use r.encode().


#!/usr/bin/python3.11

from socket import socket, AF_INET, SOCK_STREAM, SOL_SOCKET, SO_REUSEADDR

BUF_SIZE = 1024
HOST = ''
PORT = 24680
QUEUE = 1

with socket(AF_INET, SOCK_STREAM) as sock:
    sock.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen(QUEUE)
    while True:
        sc, _ = sock.accept()
        with sc:
            data = sc.recv(BUF_SIZE)
            components = data.decode().split(' ')
            ttl = 0
            try:
                for num in components:
                    ttl += int(num)
                reply = str(ttl).encode()
                sc.sendall(reply + b'\n')
            except ValueError:
                sc.sendall(b'Error\n')

#run in terminal 1: python3 add_string_of_numbers_recieved.py 
#run in terminal 2: echo "10 20 30" | nc localhost 24680