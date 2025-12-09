# Using asyncio, write a server in python3 that repeatedly waits for a newline-
# terminated string from its client. It then converts the string to an integer, and adds it
# to a global variable sum. Should the string be a newline-terminated asterisk, the
# current value of sum is sent to the client, and the connection is closed. You can test
# the server using the command nc 127.0.0.1 12345

#!/usr/bin/python3.11

from asyncio import run, start_server, StreamReader, StreamWriter

HOST = ''
PORT = 12345
ttl = 0

async def sum_numbers(reader: StreamReader, writer: StreamWriter) -> None:
    global ttl
    try:
        while True:
            local_msg = await reader.readline()
            print(local_msg)

            if local_msg == b'':
                break

            if local_msg == b'*\n':
                writer.write((str(ttl) + '\n').encode())
                await writer.drain()
                break
            val = int(local_msg)
            ttl += val
    except Exception as details:
        print(details)
        return

    writer.close()
    await writer.wait_closed()

async def main():
    server = await start_server(sum_numbers, HOST, PORT)
    await server.serve_forever()

run(main())