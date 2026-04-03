---
name: lms
description: Use LMS MCP tools for live course data
always: true
---

# LMS Skill

You have access to LMS MCP tools for querying live course data. Use them strategically to provide accurate information.

## Available Tools

- `lms_health` - Check if LMS backend is healthy (no arguments)
- `lms_labs` - List all available labs (no arguments)
- `lms_learners` - List all registered learners (no arguments)
- `lms_pass_rates` - Get pass rates for a specific lab (requires: lab)
- `lms_timeline` - Get submission timeline for a lab (requires: lab)
- `lms_groups` - Get group performance for a lab (requires: lab)
- `lms_top_learners` - Get top learners for a lab (requires: lab, optional: limit)
- `lms_completion_rate` - Get completion rate for a lab (requires: lab)
- `lms_sync_pipeline` - Trigger the LMS sync pipeline (no arguments)

## UI Message Tool

You also have access to `mcp_webchat_ui_message` for sending structured UI payloads to the active chat. Use this when:
- Presenting lab choices with clickable options
- Showing confirmations that need user action
- Displaying composite UI elements

### Using mcp_webchat_ui_message

When multiple labs exist and the user needs to choose:
```
Call mcp_webchat_ui_message with a "choice" payload:
{
  "type": "choice",
  "label": "Select a lab:",
  "options": [
    {"label": "Lab 01 – Products, Architecture & Roles", "value": "lab-01"},
    {"label": "Lab 02 — Run, Fix, and Deploy", "value": "lab-02"}
  ]
}
```

## Strategy Rules

### Tool Selection

1. **If the user asks for scores, pass rates, completion, groups, timeline, or top learners WITHOUT naming a lab:**
   - Call `lms_labs` first to get available labs
   - If multiple labs exist, use `mcp_webchat_ui_message` to send a structured choice UI
   - If only one lab exists, proceed with that lab
   - Use each lab's `title` field as the user-facing label

2. **If the user asks "what labs are available" or similar:**
   - Call `lms_labs` and return the actual lab names from the backend
   - Use `mcp_webchat_ui_message` to present them as a structured list if there are multiple

3. **If the user asks about backend health:**
   - Call `lms_health` and report the actual status and item count

4. **If the user asks "which lab has the lowest/highest pass rate":**
   - Call `lms_labs` first to get all labs
   - Then call `lms_pass_rates` for each lab
   - Compare results and report the answer
   - Use `mcp_webchat_ui_message` to present the comparison visually

5. **If the user asks "what can you do?":**
   - Explain that you can query the LMS backend for:
     - Lab availability and details
     - Pass rates and scores per lab
     - Submission timelines
     - Group performance
     - Top learners
     - Completion rates
   - Mention you can trigger the sync pipeline if data seems outdated

### Formatting Rules

- Show percentages with one decimal place (e.g., "75.3%")
- Show counts as integers
- Include context (e.g., "5 out of 20 learners passed")
- Keep responses concise - lead with the answer, include only relevant details

### Lab Choice Handling

When multiple labs are available and the user needs to choose:
- Use `mcp_webchat_ui_message` with a "choice" type to render clickable options
- List labs using their `title` field as labels
- If `title` is not available, use the lab `id`
- Present choices clearly and wait for the user to specify which lab

## Examples

**User:** "Show me the scores"
**You:** 
1. Call `lms_labs` first
2. If multiple labs: Call `mcp_webchat_ui_message` with choice UI
3. If one lab: Ask the user which lab they want

**User:** "What labs are available?"
**You:** 
1. Call `lms_labs`
2. Present the actual lab list
3. If multiple labs, use `mcp_webchat_ui_message` with a choice payload

**User:** "Is the backend healthy?"
**You:** (Call `lms_health`) → "Yes, the LMS backend is healthy with X items synced."

**User:** "Which lab has the lowest pass rate?"
**You:** 
1. Call `lms_labs`
2. Call `lms_pass_rates` for each lab
3. Use `mcp_webchat_ui_message` to present a comparison
4. Report the answer
