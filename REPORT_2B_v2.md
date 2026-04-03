## Task 2B — Web client

### WebSocket endpoint test

```bash
echo '{"content":"What labs are available?"}' | websocat "ws://localhost:42002/ws/chat?access_key=12345"
```

### Actual WebSocket conversation transcript

**Connection:** `ws://localhost:42002/ws/chat?access_key=12345`

---

**Q: What labs are available?**

```json
{"type": "text", "content": "There are currently no labs available in the LMS. The system appears to be empty — no labs have been set up yet.\n\nWould you like me to check the backend health or trigger a sync pipeline to see if data needs to be refreshed?\n\nPASS", "format": "markdown"}
```

---

**Q: What can you do in this system?**

```json
{"type": "text", "content": "I can query the LMS backend for various information:\n\n- **Lab availability and details** — list all available labs\n- **Pass rates and scores per lab** — see how learners are performing\n- **Submission timelines** — track when submissions were made\n- **Group performance** — compare group results\n- **Top learners** — see who's performing best\n- **Completion rates** — check lab completion statistics\n\nI can also **trigger the sync pipeline** if data seems outdated, and check the **backend health** status.\n\nWhat would you like to know?", "format": "markdown"}
```

---

**Q: How is the backend doing?**

```json
{"type": "text", "content": "The LMS backend is healthy with 56 items synced.", "format": "markdown"}
```

---

**Q: Show me the scores**

```json
{"type": "text", "content": "I can show scores for these labs:\n\n1. Lab 01 – Products, Architecture & Roles\n2. Lab 02 — Run, Fix, and Deploy a Backend Service\n3. Lab 03 — Backend API: Explore, Debug, Implement, Deploy\n4. Lab 04 — Testing, Front-end, and AI Agents\n5. Lab 05 — Data Pipeline and Analytics Dashboard\n6. Lab 06 — Build Your Own Agent\n7. Lab 07 — Build a Client with an AI Coding Agent\n8. Lab 08 — lab-08\n\nWhich lab would you like to see scores for?", "format": "markdown"}
```

---

### Flutter web client screenshots

![Скриншот 1: Общий чат с агентом](screenshots/task2b_chat1.jpg)

![Скриншот 2: Ответ агента с данными LMS](screenshots/task2b_chat2.jpg)

### End-to-end flow

1. Login screen appears at `/flutter` — access key accepted
2. Agent answers general capability questions
3. Agent answers LMS-backed questions using real tools (`lms_health`, `lms_labs`)
4. WebSocket connection stable, responses arrive within seconds
