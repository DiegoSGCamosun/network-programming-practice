# write a client that reads a sentence from command line and transmits it to the server and verifies the result

#!/usr/bin/env python3.11

from asyncio import run, open_connection

# Helper function to verify the math locally
def get_expected_string(text: str) -> str:
    vowels = "aeiouAEIOU"
    new_text = ""
    for char in text:
        if char in vowels:
            new_text += char * 2
        else:
            new_text += char
    return new_text

async def client():
    HOST = '127.0.0.1'
    PORT = 24680
    writer = None
    try:
        # 1. Get input from the user
        sentence = input("Enter a sentence to transmit: ")

        # 2. Connect to the server
        print(f"Connecting to {HOST}:{PORT}...")
        reader, writer = await open_connection(HOST, PORT)

        # 3. Send the sentence
        print(f"Sending: '{sentence}'")
        writer.write(sentence.encode())
        await writer.drain()

        # 4. Read the response
        # Using read(1024) instead of readline() because the server
        # doesn't explicitly add a newline at the end.
        data = await reader.read(1024)
        response = data.decode()

        print(f"Received: '{response}'")

        # 5. Verify the result
        expected = get_expected_string(sentence)

        if response == expected:
            print("VERIFICATION: PASS")
        else:
            print(f"VERIFICATION: FAIL (Expected '{expected}')")

    except ConnectionRefusedError:
        print("Error: Could not connect to server.")
    except Exception as e:
        print(f"Error: {e}")

    finally:
        # 6. Clean up
        if writer is not None:
            writer.close()
            await writer.wait_closed()

run(client())