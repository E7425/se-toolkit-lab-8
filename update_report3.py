import re

new_3a = """## Task 3A — Structured logging

### Happy-path log excerpt (request_started → request_completed with status 200)

```text
2026-04-03 18:05:48,198 INFO [lms_backend.main] [main.py:62] [trace_id=e377465cb7e740c339b92df489b68e78 span_id=dfca853c8f5f8bbc resource.service.name=Learning Management Service trace_sampled=True] - request_started
2026-04-03 18:05:48,198 INFO [lms_backend.auth] [auth.py:30] [trace_id=e377465cb7e740c339b92df489b68e78 span_id=dfca853c8f5f8bbc resource.service.name=Learning Management Service trace_sampled=True] - auth_success
2026-04-03 18:05:48,199 INFO [lms_backend.db.items] [items.py:16] [trace_id=e377465cb7e740c339b92df489b68e78 span_id=dfca853c8f5f8bbc resource.service.name=Learning Management Service trace_sampled=True] - db_query
2026-04-03 18:05:48,200 INFO [lms_backend.main] [main.py:74] [trace_id=e377465cb7e740c339b92df489b68e78 span_id=dfca853c8f5f8bbc resource.service.name=Learning Management Service trace_sampled=True] - request_completed
```

### Error-path log excerpt (db_query with error, postgres stopped)

```text
2026-04-03 18:44:10,103 INFO [lms_backend.main] [main.py:62] [trace_id=d6bd7e1218af66804393949d2bf1ae11 span_id=3652bbaec32c2805 resource.service.name=Learning Management Service trace_sampled=True] - request_started
2026-04-03 18:44:10,106 INFO [lms_backend.db.items] [items.py:16] [trace_id=d6bd7e1218af66804393949d2bf1ae11 span_id=3652bbaec32c2805 resource.service.name=Learning Management Service trace_sampled=True] - db_query
2026-04-03 18:44:10,110 ERROR [lms_backend.db.items] [items.py:23] [trace_id=d6bd7e1218af66804393949d2bf1ae11 span_id=3652bbaec32c2805 resource.service.name=Learning Management Service trace_sampled=True] - db_query
2026-04-03 18:44:10,111 INFO [lms_backend.main] [main.py:74] [trace_id=d6bd7e1218af66804393949d2bf1ae11 span_id=3652bbaec32c2805 resource.service.name=Learning Management Service trace_sampled=True] - request_completed
```

### VictoriaLogs query

Query: `_time:10m service.name:"Learning Management Service" severity:ERROR`

The VictoriaLogs UI at http://<vm-ip>:42002/utils/victorialogs/select/vmui shows filtered error entries with service.name, severity, event, and trace_id fields. Much easier than grepping through docker compose logs.

"""

new_3b = """## Task 3B — Traces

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

"""

new_3c = """## Task 3C — Observability MCP tools

### Normal conditions (no errors)

**Q: Any LMS backend errors in the last 10 minutes?**

**A:** The agent called `mcp_obs_logs_error_count({"time_window": "10m"})` and `mcp_obs_logs_search({"query": "_time:10m service.name:\\"Learning Management Service\\" severity:ERROR"})`. 

Response: "Good news — no errors detected for the LMS backend in the last 10 minutes. Both the error count summary and the detailed log search returned zero entries."

### After stopping PostgreSQL and triggering requests

Stopped PostgreSQL: `docker compose stop postgres`
Triggered 3 LMS-backed requests (health check, labs list, scores).
Restarted PostgreSQL: `docker compose start postgres`

**Q: Any LMS backend errors in the last 10 minutes?**

**A:** The agent called:
1. `mcp_obs_logs_error_count({"time_window": "10m"})` — found 7 errors
2. `mcp_obs_logs_search({"query": "_time:10m service.name:\\"Learning Management Service\\" severity:ERROR"})` — retrieved error details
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

"""

with open('REPORT.md', 'r') as f:
    content = f.read()

# Replace Task 3A
content = re.sub(
    r'## Task 3A — Structured logging.*?(?=## Task 3B)',
    new_3a + '\n\n',
    content,
    flags=re.DOTALL
)

# Replace Task 3B
content = re.sub(
    r'## Task 3B — Traces.*?(?=## Task 3C)',
    new_3b + '\n\n',
    content,
    flags=re.DOTALL
)

# Replace Task 3C
content = re.sub(
    r'## Task 3C — Observability MCP tools.*?(?=## Task 4A)',
    new_3c + '\n\n',
    content,
    flags=re.DOTALL
)

with open('REPORT.md', 'w') as f:
    f.write(content)

print('REPORT.md updated with Task 3A, 3B, 3C')
