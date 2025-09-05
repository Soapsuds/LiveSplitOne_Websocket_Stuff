# Global Hotkeys for LiveSplit One
# by thearst3rd

import asyncio
import websockets
import aiofiles
from pathlib import Path
from asyncinotify import Inotify, Mask

CONNECTIONS = set()
		# websockets.broadcast(CONNECTIONS, '{"command": "splitOrStart"}')
		# websockets.broadcast(CONNECTIONS, '{"command": "reset"}')
		# websockets.broadcast(CONNECTIONS, '{"command": "undoSplit"}')
		# websockets.broadcast(CONNECTIONS, '{"command": "skipSplit"}')
		# websockets.broadcast(CONNECTIONS, '{"command": "togglePauseOrStart"}')


async def register(websocket):
	CONNECTIONS.add(websocket)
	print("websocket connected")
	try:
		await websocket.wait_closed()
		print("websocket closed")
	finally:
		CONNECTIONS.remove(websocket)

async def startup_socket():
    address = "localhost"
    port = 5678
    ping_interval = 5
    ping_timeout = None
    async with websockets.serve(register, address, port) as server:
        print(f"Server is running! Connect LiveSplit One to ws://{address}:{port}")
        await asyncio.Future()

async def main():
	# await asyncio.gather(startup_socket(), notify_loop())
    await asyncio.gather(startup_socket(), wait_and_split())

# async def test_latency():
#     while True:
#         await asyncio.sleep(3)
#         websockets.broadcast(CONNECTIONS, '{"command": "nm"}')
#         print("sent keep alive?")

async def notify_loop():
    # Context manager to close the inotify handle after use
    with Inotify() as inotify:
        # Adding the watch can also be done outside of the context manager.
        # __enter__ doesn't actually do anything except return self.
        # This returns an asyncinotify.inotify.Watch instance
        inotify.add_watch('/home/kristian/Games/sm64coopdx/log.txt', Mask.MODIFY)
        # Iterate events forever, yielding them one at a time
        async for event in inotify:
            # Events have a helpful __repr__.  They also have a reference to
            # their Watch instance.
            # print(event)
            async with aiofiles.open('log.txt', mode='r') as f:
                last_line = ""
                async for line in f:
                    last_line = line
                
            if "split" in last_line or "start" in last_line:
                print("sending split broadcast")
                websockets.broadcast(CONNECTIONS, '{"command": "splitOrStart"}')

async def wait_and_split():
    while True:
        await asyncio.sleep(65)
        websockets.broadcast(CONNECTIONS, '{"command": "splitOrStart"}')

if __name__ == "__main__":
    asyncio.run(main())