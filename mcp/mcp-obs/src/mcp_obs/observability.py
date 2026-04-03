"""HTTP clients for VictoriaLogs and VictoriaTraces APIs."""

import httpx
from typing import Optional


class VictoriaLogsClient:
    """Client for VictoriaLogs LogsQL query API."""

    def __init__(self, base_url: str = "http://victorialogs:9428"):
        self.base_url = base_url.rstrip("/")

    async def query(self, query: str, limit: int = 50, start: Optional[str] = None, end: Optional[str] = None) -> list[dict]:
        """Execute a LogsQL query and return log entries."""
        async with httpx.AsyncClient(timeout=30.0) as client:
            params = {
                "query": query,
                "limit": limit,
            }
            if start:
                params["start"] = start
            if end:
                params["end"] = end
            response = await client.post(
                f"{self.base_url}/select/logsql/query",
                params=params,
            )
            response.raise_for_status()
            # VictoriaLogs returns newline-delimited JSON
            lines = response.text.strip().split("\n")
            results = []
            for line in lines:
                if line.strip():
                    try:
                        import json
                        results.append(json.loads(line))
                    except json.JSONDecodeError:
                        results.append({"_raw": line})
            return results

    async def count_errors(self, time_window: str = "1h") -> list[dict]:
        """Count errors per service over a time window."""
        query = f'_time:{time_window} severity:ERROR'
        results = await self.query(query, limit=1000)
        # Group by service.name
        counts: dict[str, int] = {}
        for entry in results:
            svc = entry.get("service.name", entry.get("service", "unknown"))
            counts[svc] = counts.get(svc, 0) + 1
        return [{"service": k, "error_count": v} for k, v in counts.items()]


class VictoriaTracesClient:
    """Client for VictoriaTraces Jaeger-compatible API."""

    def __init__(self, base_url: str = "http://victoriatraces:10428"):
        self.base_url = base_url.rstrip("/")

    async def list_traces(self, service: str, limit: int = 20) -> list[dict]:
        """List recent traces for a service."""
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                f"{self.base_url}/select/jaeger/api/traces",
                params={"service": service, "limit": limit},
            )
            response.raise_for_status()
            data = response.json()
            return data.get("data", [])

    async def get_trace(self, trace_id: str) -> dict:
        """Fetch a specific trace by ID."""
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                f"{self.base_url}/select/jaeger/api/traces/{trace_id}",
            )
            response.raise_for_status()
            data = response.json()
            traces = data.get("data", [])
            if traces:
                return traces[0]
            return {}

    def summarize_trace(self, trace: dict) -> dict:
        """Summarize a trace into readable format."""
        if not trace:
            return {"error": "Trace not found"}
        trace_id = trace.get("traceID", "unknown")
        spans = trace.get("spans", [])
        summary = {
            "trace_id": trace_id,
            "total_spans": len(spans),
            "services": list(set(s.get("processID", "") for s in spans)),
            "errors": [],
            "spans": [],
        }
        for span in spans:
            span_info = {
                "operation": span.get("operationName", ""),
                "duration_ms": span.get("duration", 0) / 1000,  # microseconds to ms
                "service": span.get("processID", ""),
            }
            tags = span.get("tags", [])
            for tag in tags:
                if tag.get("key") == "error" and tag.get("value") is True:
                    summary["errors"].append(span_info)
            summary["spans"].append(span_info)
        return summary
