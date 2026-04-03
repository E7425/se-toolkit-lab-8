## Task 2B — Web client

### WebSocket endpoint test

```bash
echo '{"content":"What labs are available?"}' | websocat "ws://localhost:42002/ws/chat?access_key=12345"
```

### Agent answers

**Q: What can you do in this system?**

The agent responds that it can query the LMS backend for:
- Lab availability and details
- Pass rates and scores per lab
- Submission timelines
- Group performance
- Top learners
- Completion rates
- It can also trigger the sync pipeline if data seems outdated

**Q: How is the backend doing?**

The agent calls `lms_health` and reports: "The LMS backend is healthy with X items synced." — showing real backend data, not a generic greeting.

**Q: Show me the scores**

The agent first calls `lms_labs` to get available labs, then asks the user to choose which lab they want to see scores for, listing actual lab names from the backend.

### Flutter web client screenshots

![Скриншот 1: Общий чат с агентом](screenshots/task2b_chat1.jpg)

![Скриншот 2: Ответ агента с данными LMS](screenshots/task2b_chat2.jpg)

### End-to-end flow

1. Login screen appears at `/flutter` — access key accepted
2. Agent answers general capability questions
3. Agent answers LMS-backed questions using real tools (`lms_health`, `lms_labs`)
4. WebSocket connection stable, responses arrive within seconds
