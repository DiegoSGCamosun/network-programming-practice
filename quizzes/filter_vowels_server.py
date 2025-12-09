# The following Python 3.11 server is supposed to accept connections from an unlimited number of clients,
# launch a new thread for every new connection, in each thread repeatedly read in newline-terminated strings
# from its client, filter out any lower-case vowels (a,e,i,o,u), add the filtered result to a string,
# and then print out the resulting string.  However, the program has many faults that must be corrected.
# In the blanks below, enter the line number that must be corrected, followed by a space, and then the correct code.
# Please stay as close to the spacing as the original. Make sure that errors are given in increasing
# order of their line numbers!

# You should be able to inspect this code without running it; however, if you decide to run the code,
# you can test the server using the command
# cat  -  |  nc  127.0.0.1  12345
# then start typing.  Every time you press the Return key, the line you just typed will be transmitted
# to the server at localhost port 12345.
#
# For example, if you enter the string Camosun College, then press Return, the server should print Cmsn Cllg
# on the screen (but should not send back that string to the client).  If you then enter 2025,
# followed by the Return key, the server should print Cmsn Cllg2025

#!/usr/bin/python3.11

from socket import socket, AF_INET, SOCK_STREAM, SOL_SOCKET, SO_REUSEADDR
from struct import pack, unpack
from threading import Semaphore, Thread

lock = Semaphore()

def recieve(sc):
    data = b''
    while True:
        curr_data = sc.recv(1)
        if curr_data == b'' or curr_data == b'\n':
            return data
        if curr_data in [b'a', b'e', b'i', b'o', b'u']:
            continue
        data += curr_data
    return data

filtered_string = ''

def filter_string(sc):
    global filtered_string;
    with sc:
        while True:
            data = recieve(sc)
            with lock:
                filtered_string += data.decode()
                print(filtered_string)

HOST = ''
PORT = 12345

with socket(AF_INET, SOCK_STREAM) as sock:
    sock.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen()
    while True:
        sc, _ = sock.accept()
        Thread(target = filter_string, args=(sc, )).start()