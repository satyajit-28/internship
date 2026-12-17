import asyncio
from websockets.asyncio.client import connect


async def main():
    async with connect("ws://localhost:8765") as websocket:

        while True:
            message = input("Enter message (exit to quit): ")

            if message == "exit":
                break

            await websocket.send(message)

            response = await websocket.recv()

            print(f"Server response: {response}")


asyncio.run(main())
