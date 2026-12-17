import asyncio
from websockets.asyncio.server import serve


async def echo(websocket):
    async for message in websocket:
        print(f"Recieved: {message}")

        await websocket.send(message)


async def main():
    async with serve(echo, "localhost", 8765):
        print("websocket server running on port 8765")
        await asyncio.Future()


asyncio.run(main())
