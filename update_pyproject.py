import re

# Update root pyproject.toml
with open('pyproject.toml', 'r') as f:
    content = f.read()

# Uncomment mcp-obs in workspace members
content = re.sub(
    r'# "mcp/mcp-obs",',
    '"mcp/mcp-obs",',
    content
)

# Uncomment mcp-obs in sources
content = re.sub(
    r'# mcp-obs = { path',
    'mcp-obs = { path',
    content
)

# Uncomment in pyright extraPaths
content = re.sub(
    r'# "nanobot-websocket-channel/mcp-webchat/src",',
    '"nanobot-websocket-channel/mcp-webchat/src",\n  "mcp/mcp-obs/src",',
    content
)

# Uncomment in pyright include
content = re.sub(
    r'# "nanobot-websocket-channel"',
    '"nanobot-websocket-channel",\n  "mcp/mcp-obs"',
    content
)

with open('pyproject.toml', 'w') as f:
    f.write(content)

print('pyproject.toml updated')
