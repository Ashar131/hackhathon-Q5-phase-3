# TaskFilterSkill
## Description
Determines which task status filter to use when listing tasks.
## Inputs
- user_message (string)
## Outputs
- status_filter (string) // all, pending, completed, clarify
## Rules
1. If user asks "pending" or "not done", status_filter="pending".
2. If user asks "completed" or "done", status_filter="completed".
3. If user asks "all" or no filter, status_filter="all".
4. If unclear, status_filter="clarify".