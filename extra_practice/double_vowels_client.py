# write a client that reads a sentence from command line and transmits it to the server and verifies the result

# !/usr/bin/python3.11
import socket
import sys

HOST = '127.0.0.1'  # Localhost
PORT = 24680
BUF_SIZE = 1024


def get_expected_string(text: str) -> str:
    vowels = "aeiouAEIOU"
    new_text = ""
    for char in text:
        if char in vowels:
            new_text += char * 2
        else:
            new_text += char
    return new_text


def start_client():
    # 1. Get input from Command Line Arguments or Prompt
    if len(sys.argv) > 1:
        message = " ".join(sys.argv[1:])
    else:
        message = input("Enter sentence to transmit: ")

    # 2. Connect to Server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        try:
            sock.connect((HOST, PORT))
            print(f"Connected to {HOST}:{PORT}")

            # 3. Send Data
            print(f"Sending: '{message}'")
            sock.sendall(message.encode())

            # 4. Receive Response
            data = sock.recv(BUF_SIZE)
            response = data.decode()
            print(f"Received: '{response}'")

            # 5. Verify Result
            expected = get_expected_string(message)
            if response == expected:
                print("SUCCESS: The server returned the correct doubled-vowel string.")
            else:
                print(f"FAILURE: Expected '{expected}', but got '{response}'.")

        except ConnectionRefusedError:
            print("Error: Could not connect to server. Is it running?")


if __name__ == "__main__":
    start_client()