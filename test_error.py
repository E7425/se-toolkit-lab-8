import asyncio
import json
import websockets

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": "How is the backend doing?"}))
        responses = []
        try:
            while True:
                response = await asyncio.wait_for(ws.recv(), timeout=60)
                responses.append(response)
                try:
                    data = json.loads(response)
                    if data.get("type") in ("message_complete", "final"):
                        break
                except:
                    pass
        except asyncio.TimeoutError:
            pass
        for r in responses:
            print(r)

asyncio.run(main())
