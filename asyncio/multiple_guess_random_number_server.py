# For this server, you must use Python's asyncio. The server starts out by picking a
# random number in the range from 0 to 9, inclusive. The server then waits for
# connections on localhost port 12345. The server enforces turns among its clients; it
# lets a client know its turn by transmitting the string "GO!\n". The server then expects
# a newline-terminated guess from that client. If the guess matches the random
# number, the client is informed of the win using the string "WIN\n" and the
# connection is closed. All other clients are informed of their loss using the string "NO.
# \n"and the connection is closed. Your server must not crash. You can test the server
# using the command nc 127.0.0.1 12345

#!/usr/bin/python3.11

from asyncio import run, sleep, start_server, StreamReader, StreamWriter
from random import randint

HOST = ''
PORT = 12345

guess = randint(0, 9)
print(guess)

num_clients = 0
turn = 0
over = False

async def game(reader: StreamReader, writer: StreamWriter) -> None:
    global num_clients
    global turn
    global over

    my_number = num_clients
    num_clients += 1

    while not over:
        if turn != my_number:
            await sleep(0.5)
            continue
        if over:  # 'over' could have changed due to the sleep above
            break
        writer.write(b'GO!\n')
        await writer.drain()

        reply = await reader.readline()
        try:
            if guess == int(reply.decode()):
                over = True
                writer.write(b'WIN\n')
                await writer.drain()
                writer.close()
                await writer.wait_closed()
                return
            continue

        except Exception as e:
            print(e)
            continue

        finally:
            turn = (turn + 1) % num_clients

    writer.write(b'NO.\n')
    await writer.drain()
    writer.close()
    await writer.wait_closed()
    turn = (turn + 1) % num_clients
    return

async def main():
    server = await start_server(game, HOST, PORT)
    await server.serve_forever()

run(main())