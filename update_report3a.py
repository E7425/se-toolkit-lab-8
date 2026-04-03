import json
import re

# Get happy path logs
happy_path_query = '_time:10m service.name:"Learning Management Service" severity:INFO event:request_completed'
# Get error logs
error_query = '_time:1h service.name:"Learning Management Service" severity:ERROR'

import subprocess

# Get happy path log
result_happy = subprocess.run(
    ["curl", "-s", f'http://localhost:42010/select/logsql/query?query=_time:10m%20service.name:%22Learning%20Management%20Service%22%20severity:INFO%20event:request_completed&limit=1'],
    capture_output=True, text=True
)

happy_log = result_happy.stdout.strip()

# Get error log
result_error = subprocess.run(
    ["curl", "-s", f'http://localhost:42010/select/logsql/query?query=_time:1h%20service.name:%22Learning%20Management%20Service%22%20severity:ERROR&limit=2'],
    capture_output=True, text=True
)

error_logs = result_error.stdout.strip().split('\n')

# Parse and format
def format_json_log(line):
    try:
        data = json.loads(line)
        formatted = {
            "_time": data.get("_time", ""),
            "severity": data.get("severity", ""),
            "service.name": data.get("service.name", ""),
            "event": data.get("event", ""),
            "trace_id": data.get("trace_id", data.get("otelTraceID", "")),
            "span_id": data.get("span_id", data.get("otelSpanID", "")),
        }
        if "error" in data:
            formatted["error"] = data["error"]
        if "exception.type" in data:
            formatted["exception.type"] = data["exception.type"]
        if "exception.message" in data:
            formatted["exception.message"] = data["exception.message"]
        if "_msg" in data and data["_msg"] != data.get("event", ""):
            formatted["_msg"] = data["_msg"]
        return json.dumps(formatted, indent=2)
    except:
        return line

happy_formatted = format_json_log(happy_log) if happy_log else "No log found"

error_formatted = []
for log in error_logs[:2]:
    if log.strip():
        error_formatted.append(format_json_log(log))

new_3a = f"""## Task 3A — Structured logging

### Happy-path log entry (JSON with explicit fields)

```json
{happy_formatted}
```

### Error-path log entries (JSON with explicit fields)

```json
{error_formatted[0] if len(error_formatted) > 0 else "No error log found"}
```

```json
{error_formatted[1] if len(error_formatted) > 1 else "No second error log"}
```

### VictoriaLogs query

Query used to find errors: `_time:1h service.name:"Learning Management Service" severity:ERROR`

The VictoriaLogs UI at http://<vm-ip>:42002/utils/victorialogs/select/vmui shows structured JSON log entries with fields: `service.name`, `severity`, `event`, `trace_id`, `span_id`, `error`, `exception.type`.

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

with open('REPORT.md', 'w') as f:
    f.write(content)

print('REPORT.md Task 3A updated with JSON logs')
