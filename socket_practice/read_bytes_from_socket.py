# Write a Python function that takes in a socket, and reads in bytes from the socket
# connection until a newline is encountered. All bytes read so far that are even (0, 2,
# 4, 6, 8) are then returned. Do not handle exceptions; assume all parameters are
# valid.
from socket import socket

def get_line(current_socket: socket) -> bytes:
    buffer = b''
    while True:
        data = current_socket.recv(1)
        if data == b'\n':
            return buffer
        if int.from_bytes(data, byteorder='big') & 0b1 == 0:
            buffer = buffer + data  # can overflow


# --- The "Fake" Socket ---
class MockSocket:
    def __init__(self, data_to_stream: bytes):
        self.data = data_to_stream
        self.position = 0

    def recv(self, size: int) -> bytes:
        """
        Simulates receiving 'size' bytes from the network.
        It keeps track of where we are in the data stream.
        """
        if self.position >= len(self.data):
            return b''  # Simulates connection closed

        # Slice the data to get the next chunk
        chunk = self.data[self.position: self.position + size]
        self.position += size
        return chunk


# --- Main Test Runner ---
def main():
    print("--- Testing get_line with MockSocket ---")

    # TEST CASE 1: ASCII Values
    # 'A' is 65 (Odd)
    # 'B' is 66 (Even) -> KEEP
    # 'C' is 67 (Odd)
    # 'D' is 68 (Even) -> KEEP
    # '\n' is 10 (Newline) -> STOP
    fake_network_data = b'ABCD\n'

    # Create the fake socket
    mock_sock = MockSocket(fake_network_data)

    # Run your function using the fake socket
    result = get_line(mock_sock)

    expected = b'BD'
    print(f"Input: {fake_network_data}")
    print(f"Result:   {result}")
    print(f"Expected: {expected}")
    print("PASS" if result == expected else "FAIL")

    print("-" * 20)

    # TEST CASE 2: Raw Numbers
    # 2 (Even) -> KEEP
    # 3 (Odd)
    # 4 (Even) -> KEEP
    # 10 (Newline) -> STOP
    # 8 (Even) -> Should NOT be read because it's after the newline
    raw_bytes = bytes([2, 3, 4, 10, 8])

    mock_sock_2 = MockSocket(raw_bytes)
    result_2 = get_line(mock_sock_2)

    # We expect bytes [2, 4]
    expected_2 = bytes([2, 4])

    print(f"Input: {list(raw_bytes)}")
    print(f"Result:   {list(result_2)}")
    print(f"Expected: {list(expected_2)}")
    print("PASS" if result_2 == expected_2 else "FAIL")


if __name__ == "__main__":
    main()