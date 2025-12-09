#!/usr/bin/env python3.11

from asyncio import run, start_server, StreamReader, StreamWriter


async def send_bytes(writer: StreamWriter, nums: list[int]) -> None:
    """
    Takes a list of numbers, pads it with 0s until it has length 8,
    prints each number, and sends it as a single unsigned byte.
    """
    # 1. Pad with 0s if fewer than 8
    while len(nums) < 8:
        nums.append(0)

    # 2. Process exactly 8 numbers
    for num in nums:
        print(num)  # Print locally
        # Send as one unsigned byte (0-255)
        # to_bytes(length=1, byteorder='big') is the standard way
        writer.write(int(num).to_bytes(1, byteorder='big'))

    await writer.drain()
    print("DONE")


async def handle_client(reader: StreamReader, writer: StreamWriter) -> None:
    try:
        data = await reader.readline()
        if not data:
            return

        filename = data.decode().strip()
        batch = []

        # 3. Read file and build batches
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                try:
                    num = int(line)
                    # We are assuming valid range 0-255 for bytes.
                    # If the previous requirement of [0, 15] still holds, add that check here.
                    batch.append(num)

                    # If we have 8 numbers, send the batch
                    if len(batch) == 8:
                        await send_bytes(writer, batch)
                        batch = []  # Reset for next chunk

                except ValueError:
                    continue  # Skip non-integers

            # 4. Handle leftovers (The Padding Case)
            # If the file ended and we have 1-7 numbers left in the batch
            if len(batch) > 0:
                await send_bytes(writer, batch)

    except (FileNotFoundError, OSError):
        print("Error: File not found")

    finally:
        writer.close()
        await writer.wait_closed()


async def main():
    server = await start_server(handle_client, '127.0.0.1', 12345)
    print("Server listening on 12345...")
    await server.serve_forever()


if __name__ == "__main__":
    run(main())