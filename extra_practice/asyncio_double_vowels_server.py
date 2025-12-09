# write a server (asyncio) that doubles vowels (a -> aa, e -> ee, etc.)

#!/usr/bin/python3.11

from asyncio import run, start_server, StreamReader, StreamWriter

BUF_SIZE = 1024
HOST = ''
PORT = 24680

async def double_vowels_handler(reader: StreamReader, writer: StreamWriter) -> None:
    """
    Async callback. Receives text, doubles vowels, and sends it back.
    """
    try:
        # 2. Use await reader.read() instead of recv()
        data = await reader.read(BUF_SIZE)

        # If no data, client closed connection
        if not data:
            return

        text = data.decode()

        # 3. Logic to double vowels (Same as before)
        new_text = ""
        vowels = "aeiouAEIOU"

        for char in text:
            if char in vowels:
                new_text += char * 2
            else:
                new_text += char

        # 4. Use writer.write() instead of sendall()
        # Note: write() is not async, but drain() IS async
        writer.write(new_text.encode())
        await writer.drain()

    except Exception as e:
        print(f"Error: {e}")

    finally:
        # 5. Async clean up
        # We cannot use 'with client_socket'. We must close explicitly.
        writer.close()
        await writer.wait_closed()

async def main():
    server = await start_server(double_vowels_handler, HOST, PORT)
    print(f"Asyncio Server listening on {PORT}...")
    await server.serve_forever()

run(main())