#!/usr/bin/env python
import time
from websockets.sync.server import serve

split = '{"command": "togglePauseOrStart"}'
def handler(websocket):
    websocket.send(split)
    while True:
        print("sent split")
        time.sleep(10)
        websocket.send(split)

with serve(handler, "localhost", 5678) as server:
    server.serve_forever()


# import asyncio

# from websockets.asyncio.server import serve

# async def hello(websocket):
#     name = await websocket.recv()
#     print(f"<<< {name}")

#     greeting = f"Hello {name}!"

#     await websocket.send(greeting)
#     print(f">>> {greeting}")

# async def main():
#     async with serve(hello, "localhost", 8765) as server:
#         await server.serve_forever()

# if __name__ == "__main__":
#     asyncio.run(main())