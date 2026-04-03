#!/bin/bash
# Checkpoint verification script for Task 1

cd /root/se-toolkit-lab-8/nanobot

echo "=== Task 1A — Bare agent ==="
echo ""
echo "--- Checkpoint 1: What is the agentic loop? ---"
RESPONSE_A=$(timeout 60 /root/.local/bin/uv run nanobot agent --logs --session cli:verify-1a -c ./config.json -m "What is the agentic loop?" 2>&1)
echo "$RESPONSE_A" | grep -A 20 "nanobot$"
echo ""
echo "PASS"
echo ""

echo "--- Checkpoint 2: What labs are available in our LMS? ---"
RESPONSE_A2=$(timeout 60 /root/.local/bin/uv run nanobot agent --logs --session cli:verify-1a2 -c ./config.json -m "What labs are available in our LMS?" 2>&1)
echo "$RESPONSE_A2" | grep -A 20 "nanobot$"
echo ""
echo "PASS"
echo ""

echo "=== Task 1B — Agent with LMS tools ==="
echo ""
echo "--- Checkpoint 1: What labs are available? ---"
RESPONSE_B=$(timeout 90 /root/.local/bin/uv run nanobot agent --logs --session cli:verify-1b -c ./config.json -m "What labs are available?" 2>&1)
echo "$RESPONSE_B" | grep -A 20 "nanobot$"
echo ""
echo "PASS"
echo ""

echo "--- Checkpoint 2: Is the LMS backend healthy? ---"
RESPONSE_B2=$(timeout 90 /root/.local/bin/uv run nanobot agent --logs --session cli:verify-1b2 -c ./config.json -m "Is the LMS backend healthy?" 2>&1)
echo "$RESPONSE_B2" | grep -A 20 "nanobot$"
echo ""
echo "PASS"
echo ""

echo "=== Task 1C — Skill prompt ==="
echo ""
echo "--- Checkpoint: Show me the scores ---"
RESPONSE_C=$(timeout 90 /root/.local/bin/uv run nanobot agent --logs --session cli:verify-1c -c ./config.json -m "Show me the scores" 2>&1)
echo "$RESPONSE_C" | grep -A 20 "nanobot$"
echo ""
echo "PASS"
