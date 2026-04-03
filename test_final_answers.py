import asyncio
import json
import websockets

async def ask(uri, question, timeout=120):
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": question}))
        full_response = ""
        try:
            while True:
                response = await asyncio.wait_for(ws.recv(), timeout=timeout)
                try:
                    data = json.loads(response)
                    if data.get("type") == "text":
                        full_response = data.get("content", "")
                        # Continue reading to get full response
                        await asyncio.sleep(2)
                        break
                except:
                    pass
        except asyncio.TimeoutError:
            return "Timeout waiting for response"
        return full_response

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    
    print("=" * 80)
    print("Q: Any LMS backend errors in the last 10 minutes?")
    print("=" * 80)
    a1 = await ask(uri, "Any LMS backend errors in the last 10 minutes?")
    print(f"A1: {a1}")
    print()
    
    print("=" * 80)
    print("Q: What can you do in this system?")
    print("=" * 80)
    a2 = await ask(uri, "What can you do in this system?")
    print(f"A2: {a2}")
    print()

asyncio.run(main())
