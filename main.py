# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')



# 1. The pack function (struct module)
#
# The command pack('!h', -2048) is responsible for converting the integer into the smallest possible binary format for the network.
#
#     pack: This function takes a Python data type (like an int) and converts it into raw bytes (machine code) that can be sent over a wire.
#
#     ! (Network Byte Order): This tells Python to use Big-Endian ordering. This is the standard rule for the internet (Network Protocol). It ensures that a computer using Little-Endian (like Intel/Windows) can talk to a computer using Big-Endian without mixing up the order of the bytes.
#
#     h (Short Integer): This is the format character for a signed short integer (2 bytes).
#
#         Why is this "Minimal"?
#
#             A standard Python int or a format like i (integer) usually takes 4 bytes.
#
#             A format like b (signed char) takes 1 byte, but it can only hold numbers from -128 to 127.
#
#             The number -2048 is too big for 1 byte, but it fits perfectly into 2 bytes (which covers -32,768 to 32,767). Therefore, 2 bytes is the minimal size.