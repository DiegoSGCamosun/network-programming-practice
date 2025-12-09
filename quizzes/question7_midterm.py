#!/usr/bin/env python3.11

from asyncio import run, start_server, StreamReader, StreamWriter

async def reprint_line(reader: StreamReader, writer: StreamWriter) -> None:
    # We use a loop to "repeatedly" read lines until the client stops sending
    try:
        while True:
            # 1. Wait for data from the client
            data = await reader.readline()

            # 2. Check for EOF (End of File).
            # If data is empty bytes b'', it means the client disconnected.
            if data == b'':
                break

            # 3. Decode and print the message
            # .strip() removes the newline character so it prints cleanly
            print(data.decode().strip())

    except Exception as e:
        print(f"Error: {e}")
    finally:
        # 4. Close the connection
        writer.close()
        await writer.wait_closed()


async def main():
    server = await start_server(reprint_line, '', 12345)
    print("Server is listening on port 12345...")
    await server.serve_forever()

run(main())