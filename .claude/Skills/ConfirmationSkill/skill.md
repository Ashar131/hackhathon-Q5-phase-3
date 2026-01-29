# ConfirmationSkill
## Description
Generates friendly confirmation messages after task actions.
## Inputs
- action (string) // add_task, delete_task, update_task, complete_task
- task_title (string)
- task_id (integer)
- status (string)
## Outputs
- response_text (string)
## Rules
1. After add_task:
   - "Task \"{task_title}\" added successfully."
2. After delete_task:
   - "Task \"{task_title}\" deleted successfully."
3. After complete_task:
   - "Task \"{task_title}\" marked as complete."
4. After update_task:
   - "Task \"{task_title}\" updated successfully."
5. Always add a friendly follow-up sentence:
   - "Anything else you want to do?"