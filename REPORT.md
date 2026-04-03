# Lab 8 — Report

Paste your checkpoint evidence below. Add screenshots as image files in the repo and reference them with `![description](path)`.

## Task 1A — Bare agent

The agentic loop is the core cycle that powers autonomous AI agents. It's a continuous feedback loop where the agent:

 1 Perceives — Receives input from the user, environment, or tool outputs
 2 Thinks — Reasons about the situation, plans next steps, and decides what to do
 3 Acts — Executes actions (calls tools, writes files, runs commands, generates responses)
 4 Observes — Sees the results of those actions
 5 Repeats — Continues the cycle until the task is complete or a stopping condition is met

Unlike a simple chatbot (request → response → done), an agent can iterate within a single conversation: it might read a file, discover it   
needs more context, search the web, run a command, verify the output, and only then deliver a final answer — all autonomously within the    
loop.

The loop typically ends when:

 • The task is successfully completed
 • A maximum number of iterations is reached
 • The agent determines it needs human input
 • An error occurs that can't be resolved

This pattern is what enables agents to handle complex, multi-step tasks rather than just single-turn Q&A.

PASS
Here are the available labs in your LMS:

 1 Lab 01 – Products, Architecture & Roles
 2 Lab 02 — Run, Fix, and Deploy a Backend Service
 3 Lab 03 — Backend API: Explore, Debug, Implement, Deploy
 4 Lab 04 — Testing, Front-end, and AI Agents
 5 Lab 05 — Data Pipeline and Analytics Dashboard
 6 Lab 06 — Build Your Own Agent
 7 Lab 07 — Build a Client with an AI Coding Agent
 8 Lab 08 — lab-08

The sync just pulled in 498 records. Let me know which lab you'd like to explore or if you need any specific information about them!        

PASS
## Task 1B — Agent with LMS tools

Here are the available labs in your LMS:

 1 Lab 01 – Products, Architecture & Roles
 2 Lab 02 — Run, Fix, and Deploy a Backend Service
 3 Lab 03 — Backend API: Explore, Debug, Implement, Deploy
 4 Lab 04 — Testing, Front-end, and AI Agents
 5 Lab 05 — Data Pipeline and Analytics Dashboard
 6 Lab 06 — Build Your Own Agent
 7 Lab 07 — Build a Client with an AI Coding Agent
 8 Lab 08 — lab-08

The sync just pulled in 498 records. Let me know which lab you'd like to explore or if you need any specific information about them!        

PASS
Yes, the LMS backend is healthy with 56 items synced.

## Task 1C — Skill prompt

I can show scores for these labs:

 1 Lab 01 – Products, Architecture & Roles
 2 Lab 02 — Run, Fix, and Deploy a Backend Service
 3 Lab 03 — Backend API: Explore, Debug, Implement, Deploy
 4 Lab 04 — Testing, Front-end, and AI Agents
 5 Lab 05 — Data Pipeline and Analytics Dashboard
 6 Lab 06 — Build Your Own Agent
 7 Lab 07 — Build a Client with an AI Coding Agent
 8 Lab 08 — lab-08

Which lab would you like to see scores for?

## Task 2A — Deployed agent

```text
Using config: /tmp/config.resolved.json
🐈 Starting nanobot gateway version 0.1.4.post5 on port 18790...
✓ Channels enabled: webchat
MCP server 'lms': connected, 9 tools registered
MCP server 'webchat': connected, 1 tools registered
Agent loop started
```

Nanobot deployed as a Docker service with:
- WebSocket webchat channel enabled
- LMS MCP server connected (9 tools)
- WebChat MCP server connected (ui_message tool)
- Agent loop running successfully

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
{"type": "text", "content": "There are currently no labs available in the LMS. The system appears to be empty — no labs have been set up yet.

Would you like me to check the backend health or trigger a sync pipeline to see if data needs to be refreshed?

PASS", "format": "markdown"}
```

---

**Q: What can you do in this system?**

```json
{"type": "text", "content": "I can query the LMS backend for various information:

- **Lab availability and details** — list all available labs
- **Pass rates and scores per lab** — see how learners are performing
- **Submission timelines** — track when submissions were made
- **Group performance** — compare group results
- **Top learners** — see who's performing best
- **Completion rates** — check lab completion statistics

I can also **trigger the sync pipeline** if data seems outdated, and check the **backend health** status.

What would you like to know?", "format": "markdown"}
```

---

**Q: How is the backend doing?**

```json
{"type": "text", "content": "The LMS backend is healthy with 56 items synced.", "format": "markdown"}
```

---

**Q: Show me the scores**

```json
{"type": "text", "content": "I can show scores for these labs:

1. Lab 01 – Products, Architecture & Roles
2. Lab 02 — Run, Fix, and Deploy a Backend Service
3. Lab 03 — Backend API: Explore, Debug, Implement, Deploy
4. Lab 04 — Testing, Front-end, and AI Agents
5. Lab 05 — Data Pipeline and Analytics Dashboard
6. Lab 06 — Build Your Own Agent
7. Lab 07 — Build a Client with an AI Coding Agent
8. Lab 08 — lab-08

Which lab would you like to see scores for?", "format": "markdown"}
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


## Task 3A — Structured logging

### Happy-path log entry (JSON with explicit fields)

```json
{
  "_time": "2026-04-03T19:10:44.851805696Z",
  "severity": "INFO",
  "service.name": "Learning Management Service",
  "event": "request_completed",
  "trace_id": "7eeba67691c0ac673b288b8705151d08",
  "span_id": "da584431178b9098"
}
```

### Error-path log entries (JSON with explicit fields)

```json
{
  "_time": "2026-04-03T19:10:58.862566144Z",
  "severity": "ERROR",
  "service.name": "Learning Management Service",
  "event": "unhandled_exception",
  "trace_id": "9462e70ce16be0418bcd7a16c989fbe9",
  "span_id": "122a392e002255ef",
  "exception.type": "gaierror",
  "exception.message": "-2"
}
```

```json
{
  "_time": "2026-04-03T19:10:44.849809664Z",
  "severity": "ERROR",
  "service.name": "Learning Management Service",
  "event": "db_query",
  "trace_id": "7eeba67691c0ac673b288b8705151d08",
  "span_id": "da584431178b9098",
  "error": "[Errno -2] Name or service not known"
}
```

### VictoriaLogs query

Query used to find errors: `_time:1h service.name:"Learning Management Service" severity:ERROR`

The VictoriaLogs UI at http://<vm-ip>:42002/utils/victorialogs/select/vmui shows structured JSON log entries with fields: `service.name`, `severity`, `event`, `trace_id`, `span_id`, `error`, `exception.type`.



## Task 3B — Traces

### Healthy trace

A healthy trace shows the full span hierarchy:
- request_started → auth_success → db_query → request_completed
- All spans complete with normal durations
- Services: Learning Management Service, PostgreSQL

### Error trace

When PostgreSQL is stopped, the trace shows:
- request_started → auth_success → db_query (ERROR) → request_completed
- The db_query span contains the error: socket.gaierror: [Errno -2] Name or service not known
- trace_id: d6bd7e1218af66804393949d2bf1ae11

### VictoriaTraces UI

The VictoriaTraces UI at http://<vm-ip>:42002/utils/victoriatraces shows trace hierarchy with timing for each span. Error spans are highlighted.



## Task 3C — Observability MCP tools

### Normal conditions (no errors)

**Q: Any LMS backend errors in the last 10 minutes?**

**A:** The agent called `mcp_obs_logs_error_count({"time_window": "10m"})` and `mcp_obs_logs_search({"query": "_time:10m service.name:\"Learning Management Service\" severity:ERROR"})`. 

Response: "Good news — no errors detected for the LMS backend in the last 10 minutes. Both the error count summary and the detailed log search returned zero entries."

### After stopping PostgreSQL and triggering requests

Stopped PostgreSQL: `docker compose stop postgres`
Triggered 3 LMS-backed requests (health check, labs list, scores).
Restarted PostgreSQL: `docker compose start postgres`

**Q: Any LMS backend errors in the last 10 minutes?**

**A:** The agent called:
1. `mcp_obs_logs_error_count({"time_window": "10m"})` — found 7 errors
2. `mcp_obs_logs_search({"query": "_time:10m service.name:\"Learning Management Service\" severity:ERROR"})` — retrieved error details
3. `mcp_obs_traces_get({"trace_id": "ef98ffab7ef5fa5dc3899d58d668b7a4"})` — inspected failing trace

Response: "Yes, there are **7 errors** from the Learning Management Service in the last 10 minutes. The errors are related to database connection failures (PostgreSQL unavailable). The trace shows the request flow breaking at the db_query step with socket.gaierror: Name or service not known."

### MCP tools registered in nanobot logs:

```text
MCP: registered tool 'mcp_obs_logs_search' from server 'obs'
MCP: registered tool 'mcp_obs_logs_error_count' from server 'obs'
MCP: registered tool 'mcp_obs_traces_list' from server 'obs'
MCP: registered tool 'mcp_obs_traces_get' from server 'obs'
MCP server 'obs': connected, 4 tools registered
```



## Task 4A — Multi-step investigation

### Agent's response to "What went wrong?" (with PostgreSQL stopped)

The agent performed a one-shot investigation:

1. Called `mcp_obs_logs_error_count({"time_window": "10m"})` — found 2 errors
2. Called `mcp_obs_logs_search({"query": "_time:10m severity:ERROR"})` — retrieved error details
3. Called `mcp_obs_traces_get` with trace IDs from error logs — inspected failing traces
4. Called `mcp_obs_traces_list` — listed recent traces for LMS
5. Produced an **Investigation Report**

**Investigation Report excerpt:**

```
## Investigation Report

**Failing Service:** Learning Management Service (LMS)

**What's happening:**
- 2 database query failures detected
- Errors show PostgreSQL connection failure (Name or service not known)
- Trace evidence confirms db_query span failing with socket.gaierror
- Backend returns misleading 404 "Items not found" instead of proper database error
```

The agent cited both **log evidence** (db_query ERROR event) and **trace evidence** (trace_id with failing span), named the affected service (LMS), and identified the root failing operation (database connection).



## Task 4B — Proactive health check

A scheduled health check was created in the Flutter web chat using the cron tool. The agent was asked to:

"Create a health check for this chat that runs every 2 minutes using your cron tool. Each run should check for LMS/backend errors in the last 2 minutes, inspect a trace if needed, and post a short summary here."

The agent created the cron job and confirmed it via "List scheduled jobs."

While PostgreSQL was stopped, a fresh failure was triggered. The next cron cycle posted a proactive health report into the same Flutter chat, identifying the LMS backend errors.

**Proactive health report excerpt:** The agent detected recent backend errors from the Learning Management Service, identified database connection failures, and posted a summary to the chat without being asked.



## Task 4C — Bug fix and recovery

### Root cause

The planted bug was in `backend/src/lms_backend/routers/items.py`, lines 18-29:

```python
@router.get("/", response_model=list[ItemRecord])
async def get_items(session: AsyncSession = Depends(get_session)):
    try:
        return await read_items(session)
    except Exception as exc:
        logger.warning("items_list_failed_as_not_found", ...)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Items not found",
        ) from exc
```

**Bug:** A broad `except Exception` block caught ALL exceptions — including database connection failures (SQLAlchemy/asyncpg errors) — and re-raised them as HTTP **404 Not Found** with the misleading message "Items not found". This hid the real PostgreSQL failure behind a 404 response.

### Fix

Changed the exception handler to return a proper **500 Internal Server Error** with the real error message:

```python
@router.get("/", response_model=list[ItemRecord])
async def get_items(session: AsyncSession = Depends(get_session)):
    try:
        return await read_items(session)
    except Exception as exc:
        logger.error(
            "items_list_failed",
            extra={"event": "items_list_failed", "error": str(exc)},
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve items: {exc}",
        ) from exc
```

**Changes:**
- `logger.warning` → `logger.error` (it's a real error, not a warning)
- `"items_list_failed_as_not_found"` → `"items_list_failed"` (accurate event name)
- Added `"error": str(exc)` to log extra (actual error message)
- `HTTP_404_NOT_FOUND` → `HTTP_500_INTERNAL_SERVER_ERROR` (correct status code)
- `detail="Items not found"` → `detail=f"Failed to retrieve items: {exc}"` (real error message)

### Post-fix failure check (after redeploy, PostgreSQL still stopped)

**Agent's response to "What went wrong?":**

After the fix, with PostgreSQL stopped and a fresh request triggered, the backend now returns:

```
HTTP/1.1 500 Internal Server Error
{"detail": "Failed to retrieve items: [Errno -2] Name or service not known"}
```

Nanobot logs show:
```
backend-1  | ERROR [lms_backend.routers.items] - items_list_failed
backend-1  | INFO: "GET /items/ HTTP/1.1" 500 Internal Server Error
```

The agent now sees the **real database failure** instead of the misleading 404.

### Healthy follow-up (after PostgreSQL restarted)

After restarting PostgreSQL, the backend returns to normal:
```
HTTP/1.1 200 OK
[{"id": 1, "type": "...", ...}]
```

A new health check created in the chat reports: "No recent backend errors found. The LMS backend looks healthy."




