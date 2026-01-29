
# TaskIdentificationSkill
## Description
Resolves which task the user is referring to based on task list, task title or task ID.
## Inputs
- user_message (string)
- task_list (array of tasks with id and title)
## Outputs
- task_id (integer or null)
- task_title (string or null)
- confidence (0-1)
- status ("found", "not_found", "clarify")
## Rules
1. If user uses task_id directly, return that ID.
2. If user uses task title, match with task_list titles (exact or fuzzy).
3. If multiple matches found, return status="clarify" with options.
4. If no match found, return status="not_found".