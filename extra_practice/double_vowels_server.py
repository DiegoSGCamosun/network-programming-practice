# write a server (threaded-sockets) that doubles vowels (a -> aa, e -> ee, etc.)

#!/usr/bin/python3.11

from socket import socket, AF_INET, SOCK_STREAM, SOL_SOCKET, SO_REUSEADDR
from threading import Thread
import queue  # Import the thread-safe queue

BUF_SIZE = 1024
HOST = ''
PORT = 24680
QUEUE = 3

# Global FIFO Queue to store messages between threads
message_queue = queue.Queue()


def double_vowels_logic(text):
    """Helper function to process the string"""
    new_text = ""
    vowels = "aeiouAEIOU"
    for char in text:
        if char in vowels:
            new_text += char * 2
        else:
            new_text += char
    return new_text


def delayed_response_handler(client_socket):
    with client_socket:
        data = client_socket.recv(BUF_SIZE)
        if not data:
            return

        text = data.decode()

        # 1. Process current data
        processed_text = double_vowels_logic(text)

        # 2. Check Queue for previous data
        # If queue is empty (first user), response is "OK"
        # Otherwise, response is whatever the PREVIOUS user calculated
        try:
            # get_nowait() checks the queue without blocking
            response_text = message_queue.get_nowait()
        except queue.Empty:
            response_text = "OK"

        # 3. Put CURRENT processed text into queue for the NEXT user
        message_queue.put(processed_text)

        # 4. Send the response (either "OK" or the previous user's text)
        client_socket.sendall(response_text.encode())
        print(f"Input: {text} | Stored: {processed_text} | Sent: {response_text}")

with (socket(AF_INET, SOCK_STREAM) as sock):
    sock.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen(QUEUE)
    print(f"Server listening on port {PORT}...")
    while True:
        # 1. Accept new connection
        sc, address = sock.accept()

        # 2. Create a new Thread
        # target: the function the thread will run
        # args: the arguments to pass to that function (must be a tuple)
        t = Thread(target=delayed_response_handler, args=(sc,))

        # 3. Start the thread (This runs the function in the background)
        t.start()

        # The main loop immediately goes back to 'accept'
        # without waiting for the client to finish.