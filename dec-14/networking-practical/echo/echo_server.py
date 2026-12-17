import asyncio  # handles asynchrounous operations
from websockets.asyncio.server import serve  # serve creates the webSocket server


async def echo_handler(websocket):  # handler function
    print("Client connected!")

    try:
        async for message in websocket:
            print("Received:", message)
            await websocket.send(message)
            print("Sent:", message)
    except Exception as error:
        print("Connection error:", error)
    finally:
        print("Client disconnected!")


async def main():

    async with serve(echo_handler, "localhost", 8765) as server:
        print("websocket server running on ws://localhost:8765")
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
