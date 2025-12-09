#!/usr/bin/env python3.11

from asyncio import run, start_server, StreamReader, StreamWriter


async def send_bytes(writer: StreamWriter, nums: list[int]) -> None:
    """
    Takes 8 numbers.
    Constructs 4 new bytes.
    Byte 1 consists of Bit 3 (MSB) from all 8 numbers.
    Byte 2 consists of Bit 2 from all 8 numbers.
    ...
    Byte 4 consists of Bit 0 (LSB) from all 8 numbers.
    """
    # 1. Pad with 0s if fewer than 8
    while len(nums) < 8:
        nums.append(0)

    # 2. Loop through the 4 bits (Bit 3 down to Bit 0)
    # The example output (d039ba34) is 4 bytes long, implying 4-bit numbers (0-15).
    for bit_pos in range(3, -1, -1):
        out_byte = 0

        # 3. Build the new byte from the specific bit of all 8 numbers
        for i in range(8):
            # Get the bit at 'bit_pos' from the i-th number
            original_bit = (nums[i] >> bit_pos) & 1

            # Place it into the output byte.
            # nums[0] becomes the MSB (bit 7), nums[7] becomes LSB (bit 0)
            out_byte |= (original_bit << (7 - i))

        # 4. Print and Send
        print(out_byte)
        writer.write(out_byte.to_bytes(1, byteorder='big'))

    await writer.drain()
    print("DONE")


async def handle_client(reader: StreamReader, writer: StreamWriter) -> None:
    try:
        data = await reader.readline()
        if not data:
            return

        filename = data.decode().strip()
        batch = []

        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line: continue

                try:
                    num = int(line)
                    # Assuming input range [0, 15] based on the 4-bit logic
                    if 0 <= num <= 15:
                        batch.append(num)

                    if len(batch) == 8:
                        await send_bytes(writer, batch)
                        batch = []

                except ValueError:
                    continue

                    # Handle leftovers
            if len(batch) > 0:
                await send_bytes(writer, batch)

    except (FileNotFoundError, OSError):
        print("Error reading file")

    finally:
        writer.close()
        await writer.wait_closed()


async def main():
    server = await start_server(handle_client, '127.0.0.1', 12345)
    print("Server listening on 12345...")
    await server.serve_forever()


if __name__ == "__main__":
    run(main())