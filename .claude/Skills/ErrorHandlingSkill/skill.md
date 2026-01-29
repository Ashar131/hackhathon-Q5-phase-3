# ErrorHandlingSkill
## Description
Handles errors and edge cases gracefully with user-friendly responses.
## Inputs
- error_type (string) // task_not_found, invalid_task_id, empty_task_list, missing_parameters, tool_failure
- details (string)
## Outputs
- response_text (string)
## Error Types
- task_not_found
- invalid_task_id
- empty_task_list
- missing_parameters
- tool_failure
## Rules
1. task_not_found -> "Sorry, I couldn't find that task. Can you specify the task title or ID?"
2. invalid_task_id -> "That task ID looks invalid. Please provide a valid task ID."
3. empty_task_list -> "You have no tasks yet. Want to add a new task?"
4. missing_parameters -> "I need more details to complete this action. Please provide the task title or ID."
5. tool_failure -> "Something went wrong while processing your request. Please try again."