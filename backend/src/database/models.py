# Import all models here to ensure they are registered with SQLAlchemy
from src.models.task import Task  # noqa: F401
from src.models.conversation import Conversation, Message  # noqa: F401