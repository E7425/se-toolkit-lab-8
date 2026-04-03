import asyncio
import json
import websockets

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": "What labs are available?"}))
        print("Waiting for response...")
        while True:
            response = await ws.recv()
            print(f"Response: {response}")
            # Check if this is the final response
            try:
                data = json.loads(response)
                if data.get("type") == "message_complete":
                    break
            except:
                break

asyncio.run(main())
