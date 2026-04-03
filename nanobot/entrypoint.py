import json
import os


def main():
    # Read the base config
    config_path = "/app/nanobot/config.json"
    with open(config_path, "r") as f:
        config = json.load(f)

    # Override LLM provider settings from env vars
    llm_api_key = os.environ.get("LLM_API_KEY")
    llm_api_base_url = os.environ.get("LLM_API_BASE_URL")
    llm_api_model = os.environ.get("LLM_API_MODEL")

    if llm_api_key:
        config["providers"]["custom"]["apiKey"] = llm_api_key
    if llm_api_base_url:
        config["providers"]["custom"]["apiBase"] = llm_api_base_url
    if llm_api_model:
        config["agents"]["defaults"]["model"] = llm_api_model

    # Override gateway host/port from env vars
    gateway_host = os.environ.get("NANOBOT_GATEWAY_CONTAINER_ADDRESS")
    gateway_port = os.environ.get("NANOBOT_GATEWAY_CONTAINER_PORT")

    if gateway_host:
        config.setdefault("gateway", {})["host"] = gateway_host
    if gateway_port:
        config.setdefault("gateway", {})["port"] = int(gateway_port)

    # Override LMS MCP server env vars
    lms_backend_url = os.environ.get("NANOBOT_LMS_BACKEND_URL")
    lms_api_key = os.environ.get("NANOBOT_LMS_API_KEY")

    if lms_backend_url or lms_api_key:
        mcp_servers = config.setdefault("tools", {}).setdefault("mcpServers", {})
        lms_env = mcp_servers.setdefault("lms", {}).setdefault("env", {})
        if lms_backend_url:
            lms_env["NANOBOT_LMS_BACKEND_URL"] = lms_backend_url
        if lms_api_key:
            lms_env["NANOBOT_LMS_API_KEY"] = lms_api_key

    # Enable webchat channel from env vars
    webchat_host = os.environ.get("NANOBOT_WEBCHAT_CONTAINER_ADDRESS")
    webchat_port = os.environ.get("NANOBOT_WEBCHAT_CONTAINER_PORT")
    access_key = os.environ.get("NANOBOT_ACCESS_KEY")

    if webchat_host or webchat_port or access_key:
        channels = config.setdefault("channels", {})
        webchat_channel = channels.setdefault("webchat", {})
        webchat_channel["enabled"] = True
        webchat_channel.setdefault("allowFrom", ["*"])
        if webchat_host:
            webchat_channel["host"] = webchat_host
        if webchat_port:
            webchat_channel["port"] = int(webchat_port)
        if access_key:
            webchat_channel["accessKey"] = access_key

    # Add mcp_webchat MCP server for structured UI messages
    mcp_webchat_ui_relay_url = os.environ.get("NANOBOT_WEBCHAT_UI_RELAY_URL")
    mcp_webchat_ui_relay_token = os.environ.get("NANOBOT_WEBCHAT_UI_RELAY_TOKEN")

    if mcp_webchat_ui_relay_url or mcp_webchat_ui_relay_token:
        mcp_servers = config.setdefault("tools", {}).setdefault("mcpServers", {})
        mcp_servers["webchat"] = {
            "command": "python",
            "args": ["-m", "mcp_webchat"],
            "env": {}
        }
        if mcp_webchat_ui_relay_url:
            mcp_servers["webchat"]["env"]["NANOBOT_WEBCHAT_UI_RELAY_URL"] = mcp_webchat_ui_relay_url
        if mcp_webchat_ui_relay_token:
            mcp_servers["webchat"]["env"]["NANOBOT_WEBCHAT_UI_RELAY_TOKEN"] = mcp_webchat_ui_relay_token

    # Add mcp_obs MCP server for observability (VictoriaLogs and VictoriaTraces)
    mcp_servers = config.setdefault("tools", {}).setdefault("mcpServers", {})
    mcp_servers["obs"] = {
        "command": "python",
        "args": ["-m", "mcp_obs"],
        "env": {}
    }

    # Write resolved config to a writable location
    resolved_path = "/tmp/config.resolved.json"
    with open(resolved_path, "w") as f:
        json.dump(config, f, indent=2)

    print(f"Using config: {resolved_path}")

    # Determine workspace path
    workspace = os.environ.get("NANOBOT_WORKSPACE", "/app/nanobot/workspace")

    # Launch nanobot gateway
    os.execvp("nanobot", [
        "nanobot",
        "gateway",
        "--config",
        resolved_path,
        "--workspace",
        workspace,
    ])


if __name__ == "__main__":
    main()
