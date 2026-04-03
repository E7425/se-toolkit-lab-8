"""Tool specifications for observability MCP server."""

from mcp.types import Tool

from .observability import VictoriaLogsClient, VictoriaTracesClient


async def handle_logs_search(ctx, arguments: dict) -> dict:
    """Search logs using LogsQL query."""
    query = arguments.get("query", "_time:1h")
    limit = arguments.get("limit", 20)
    client: VictoriaLogsClient = ctx.logs_client
    results = await client.query(query, limit=limit)
    if not results:
        return {"query": query, "count": 0, "message": "No log entries found"}
    formatted = []
    for entry in results:
        line = {
            "time": entry.get("_time", entry.get("timestamp", "")),
            "severity": entry.get("severity", entry.get("level", "")),
            "service": entry.get("service.name", entry.get("service", "")),
            "event": entry.get("event", entry.get("message", "")),
            "trace_id": entry.get("trace_id", ""),
        }
        if "_raw" in entry:
            line["raw"] = entry["_raw"][:200]
        formatted.append(line)
    return {"query": query, "count": len(formatted), "results": formatted}


async def handle_logs_error_count(ctx, arguments: dict) -> dict:
    """Count errors per service."""
    time_window = arguments.get("time_window", "1h")
    client: VictoriaLogsClient = ctx.logs_client
    results = await client.count_errors(time_window=time_window)
    return {"time_window": time_window, "error_counts": results}


async def handle_traces_list(ctx, arguments: dict) -> dict:
    """List recent traces for a service."""
    service = arguments.get("service", "Learning Management Service")
    limit = arguments.get("limit", 10)
    client: VictoriaTracesClient = ctx.traces_client
    traces = await client.list_traces(service=service, limit=limit)
    if not traces:
        return {"service": service, "count": 0, "message": "No traces found"}
    formatted = []
    for trace in traces:
        formatted.append({
            "trace_id": trace.get("traceID", ""),
            "spans": len(trace.get("spans", [])),
            "start_time": trace.get("startTime", ""),
        })
    return {"service": service, "count": len(formatted), "traces": formatted}


async def handle_traces_get(ctx, arguments: dict) -> dict:
    """Get a specific trace and summarize it."""
    trace_id = arguments.get("trace_id", "")
    if not trace_id:
        return {"error": "trace_id is required"}
    client: VictoriaTracesClient = ctx.traces_client
    trace = await client.get_trace(trace_id)
    summary = client.summarize_trace(trace)
    return summary


# Tool specifications
TOOL_SPECS = [
    Tool(
        name="logs_search",
        description="Search logs by LogsQL query and/or time range. Use service.name for filtering (e.g. 'Learning Management Service'). Use severity:ERROR for errors.",
        inputSchema={
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "LogsQL query, e.g. '_time:10m service.name:\"Learning Management Service\" severity:ERROR'",
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of results (default 20)",
                },
            },
            "required": ["query"],
        },
    ),
    Tool(
        name="logs_error_count",
        description="Count errors per service over a time window. Returns a summary of error counts by service.",
        inputSchema={
            "type": "object",
            "properties": {
                "time_window": {
                    "type": "string",
                    "description": "Time window, e.g. '10m', '1h', '30m' (default '1h')",
                },
            },
        },
    ),
    Tool(
        name="traces_list",
        description="List recent traces for a service. Use service name like 'Learning Management Service'.",
        inputSchema={
            "type": "object",
            "properties": {
                "service": {
                    "type": "string",
                    "description": "Service name, e.g. 'Learning Management Service'",
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of traces (default 10)",
                },
            },
            "required": ["service"],
        },
    ),
    Tool(
        name="traces_get",
        description="Fetch a specific trace by ID and show span hierarchy with errors.",
        inputSchema={
            "type": "object",
            "properties": {
                "trace_id": {
                    "type": "string",
                    "description": "Trace ID from logs or traces_list",
                },
            },
            "required": ["trace_id"],
        },
    ),
]

TOOLS_BY_NAME = {
    "logs_search": handle_logs_search,
    "logs_error_count": handle_logs_error_count,
    "traces_list": handle_traces_list,
    "traces_get": handle_traces_get,
}
