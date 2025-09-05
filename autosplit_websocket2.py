import asyncio
from websockets.asyncio.server import serve
from pathlib import Path
from asyncinotify import Inotify, Mask

split = '{"command": "splitOrStart"}'

async def split_manager(websocket):
    with Inotify() as inotify:
        inotify.add_watch('/home/kristian/Games/sm64coopdx/log.txt', Mask.MODIFY)
        # Iterate events forever, yielding them one at a time
        async for event in inotify:
            await websocket.send(split)
            

async def main():
    async with serve(split_manager, "localhost", 5678) as server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())