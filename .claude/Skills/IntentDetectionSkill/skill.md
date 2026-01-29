# IntentDetectionSkill
## Description
Detects user intent from natural language and classifies it into task actions.
## Inputs
- user_message (string)
## Outputs
- intent (string)
- confidence (0-1)
- parameters (object)
## Supported Intents
- add_task
- list_tasks
- update_task
- delete_task
- complete_task
## Rules
1. Use keyword mapping:
   - add_task: add, create, remember, note, new task, make a task
   - list_tasks: show, list, see, what do I have, pending, completed, all tasks, tasks
   - update_task: change, update, rename, edit, modify
   - delete_task: delete, remove, cancel, discard
   - complete_task: done, complete, finished, mark as done, mark complete
2. If multiple intents match, choose highest confidence.
3. If unclear, return intent="clarify" with a short question in parameters.