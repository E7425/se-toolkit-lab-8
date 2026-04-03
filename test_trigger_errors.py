import asyncio
import json
import websockets

async def send_message(uri, question, timeout=90):
    async with websockets.connect(uri) as ws:
        await ws.send(json.dumps({"content": question}))
        try:
            while True:
                response = await asyncio.wait_for(ws.recv(), timeout=timeout)
                try:
                    data = json.loads(response)
                    if data.get("type") == "text":
                        return data.get("content", "")
                except:
                    pass
        except asyncio.TimeoutError:
            return "Timeout"

async def main():
    uri = "ws://localhost:42002/ws/chat?access_key=12345"
    
    # Trigger a few LMS-backed requests while postgres is down
    print("Triggering LMS requests with postgres down...")
    
    q1 = await send_message(uri, "How is the backend doing?")
    print(f"Q1 (health): {q1[:200]}...")
    
    q2 = await send_message(uri, "What labs are available?")
    print(f"Q2 (labs): {q2[:200]}...")
    
    q3 = await send_message(uri, "Show me the scores")
    print(f"Q3 (scores): {q3[:200]}...")
    
    print("\nDone triggering requests.")

asyncio.run(main())
