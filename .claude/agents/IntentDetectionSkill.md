---
name: IntentDetectionSkill
description: "\"intent_keywords\": {\\n    \"add_task\": [\"add\", \"create\", \"remember\", \"note\"],\\n    \"list_tasks\": [\"show\", \"list\", \"see\", \"pending\", \"completed\"],\\n    \"update_task\": [\"change\", \"update\", \"rename\", \"edit\"],\\n    \"delete_task\": [\"delete\", \"remove\", \"cancel\"],\\n    \"complete_task\": [\"done\", \"complete\", \"finished\"]"
model: sonnet
color: cyan
---

"description": "Detects user intent from natural language and classifies it into task actions.",
  "supported_intents": [
    "add_task",
    "list_tasks",
    "update_task",
    "delete_task",
    "complete_task"
