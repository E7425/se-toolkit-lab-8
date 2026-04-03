---
name: observability
description: Use observability tools to investigate errors, logs, and traces
always: false
---

# Observability Skill

You have access to observability tools for querying structured logs and distributed traces from VictoriaLogs and VictoriaTraces.

## Available Tools

### Log Tools (VictoriaLogs)
- `logs_search` — Search logs by LogsQL query and time range
  - Arguments: `query` (required), `limit` (optional, default 20)
  - Example query: `_time:10m service.name:"Learning Management Service" severity:ERROR`
  - Use field names: `service.name`, `severity`, `event`, `trace_id`

- `logs_error_count` — Count errors per service over a time window
  - Arguments: `time_window` (optional, default '1h')
  - Returns: list of services with error counts

### Trace Tools (VictoriaTraces)
- `traces_list` — List recent traces for a service
  - Arguments: `service` (required), `limit` (optional, default 10)
  - Returns: list of traces with trace_id, span count, start time

- `traces_get` — Fetch a specific trace by ID
  - Arguments: `trace_id` (required)
  - Returns: summarized trace with span hierarchy and errors

## Investigation Strategy

### When the user asks "What went wrong?" or "Check system health":
This is a **one-shot investigation** — execute these steps in order without asking the user:

1. **Call `logs_error_count`** with a narrow recent window (e.g. "5m" or "10m") to see if there are fresh errors
2. **Call `logs_search`** scoped to the failing service: `_time:10m service.name:"Learning Management Service" severity:ERROR` — look for `event`, `error`, `exception.type`, and `trace_id` fields
3. **Call `traces_get`** with the most recent trace_id from the error logs to see the full request flow
4. **Write a single coherent investigation report** that:
   - States what service is failing
   - Cites specific log evidence (event name, error message)
   - Cites trace evidence (which span failed, what operation)
   - Names the root failing operation
   - Does NOT dump raw JSON

### When the user asks about errors:
1. Call `logs_error_count` with a narrow time window (e.g. "10m") to check for recent errors
2. If errors exist, call `logs_search` with a query like `_time:10m service.name:"Learning Management Service" severity:ERROR` to inspect details
3. If a `trace_id` appears in the logs, call `traces_get` to fetch the full trace
4. Summarize findings concisely — do NOT dump raw JSON
5. Explain what went wrong and where in the request flow

### When the user asks about a specific issue:
1. Start with `logs_search` using relevant filters
2. Extract trace IDs if present
3. Use `traces_get` to see the full request flow
4. Report the root cause and affected services

### Good query examples:
- Recent LMS errors: `_time:10m service.name:"Learning Management Service" severity:ERROR`
- All errors: `_time:1h severity:ERROR`
- Specific event: `_time:1h event:"db_query"`

### Formatting Rules
- Summarize findings in plain language
- Mention affected services and time ranges
- Include trace IDs only if the user needs them for debugging
- Use the shared structured-ui skill for presenting choices if multiple time windows or services exist
