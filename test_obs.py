import asyncio
import json
import websockets

async def ask(uri, question, timeout=90):
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": question}))
        responses = []
        try:
            while True:
                response = await asyncio.wait_for(ws.recv(), timeout=timeout)
                responses.append(response)
                try:
                    data = json.loads(response)
                    if data.get("type") == "text":
                        content = data.get("content", "")
                        return content
                except:
                    pass
        except asyncio.TimeoutError:
            return f"Timeout after {len(responses)} messages"
        return responses[-1] if responses else "No response"

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    
    print("=" * 80)
    print("Q1: Any LMS backend errors in the last 10 minutes?")
    print("=" * 80)
    a1 = await ask(uri, "Any LMS backend errors in the last 10 minutes?")
    print(f"A1: {a1}")
    print()

asyncio.run(main())
