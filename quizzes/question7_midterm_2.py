#!/usr/bin/env python3.11

from asyncio import run, start_server, StreamReader, StreamWriter


async def handle_client(reader: StreamReader, writer: StreamWriter) -> None:
    """
    Reads a filename from the client, opens it, and prints integers in range [0, 15].
    Closes connection immediately after or on error.
    """
    try:
        # 1. Read the filename from the client
        data = await reader.readline()
        if not data:
            return

        filename = data.decode().strip()

        # 2. Attempt to open and process the file
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                # Skip empty lines if any (optional, but good practice)
                if not line:
                    continue

                # 3. Convert to int (Raises ValueError if non-integer)
                num = int(line)

                # 4. Check range [0, 15]
                if 0 <= num <= 15:
                    print(num)

    except (FileNotFoundError, ValueError, OSError):
        # Handles missing files OR non-integer contents
        print("Error: Invalid file or content")

    finally:
        # 5. Always close the connection
        writer.close()
        await writer.wait_closed()


async def main():
    # Listen on localhost port 12345
    server = await start_server(handle_client, '127.0.0.1', 12345)
    print("Server is ready. Waiting for filenames...")
    await server.serve_forever()


if __name__ == "__main__":
    run(main())