import asyncio
import json
import websockets
import sys

async def ask(uri, question):
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": question}))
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
        # Extract text content
        for r in responses:
            try:
                data = json.loads(r)
                if data.get("type") == "text":
                    return data.get("content", "")
            except:
                pass
        return responses[-1] if responses else "No response"

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    
    q1 = "What can you do in this system?"
    a1 = await ask(uri, q1)
    print(f"Q: {q1}")
    print(f"A: {a1}")
    print()
    
    q2 = "How is the backend doing?"
    a2 = await ask(uri, q2)
    print(f"Q: {q2}")
    print(f"A: {a2}")
    print()
    
    q3 = "Show me the scores"
    a3 = await ask(uri, q3)
    print(f"Q: {q3}")
    print(f"A: {a3}")

asyncio.run(main())
