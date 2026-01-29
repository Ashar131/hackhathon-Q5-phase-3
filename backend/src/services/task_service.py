from sqlmodel import Session, select, func
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from src.models.task import Task, TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, session: Session):
        self.session = session

    def create_task(self, task: TaskCreate) -> Task:
        """
        Create a new task
        """
        db_task = Task.model_validate(task.model_dump())

        self.session.add(db_task)
        self.session.commit()
        self.session.refresh(db_task)

        return db_task

    def get_task_by_id(self, task_id: UUID) -> Optional[Task]:
        """
        Get a specific task by ID
        """
        statement = select(Task).where(Task.id == task_id)
        return self.session.exec(statement).first()

    def get_tasks(
        self,
        skip: int = 0,
        limit: int = 100,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[Task]:
        """
        Get all tasks with optional filtering
        """
        statement = select(Task)

        # Apply filters
        if status:
            statement = statement.where(Task.status == status.lower())

        if priority:
            statement = statement.where(Task.priority == priority.lower())

        if search:
            statement = statement.where(
                (Task.title.contains(search)) | (Task.description.contains(search))
            )

        # Apply pagination
        statement = statement.offset(skip).limit(limit)

        return self.session.exec(statement).all()

    def update_task(self, task_id: UUID, task_update: TaskUpdate) -> Optional[Task]:
        """
        Update a specific task
        """
        db_task = self.get_task_by_id(task_id)

        if not db_task:
            return None

        # Update the task with the provided data
        update_data = task_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)

        db_task.updated_at = datetime.utcnow()

        self.session.add(db_task)
        self.session.commit()
        self.session.refresh(db_task)

        return db_task

    def delete_task(self, task_id: UUID) -> bool:
        """
        Delete a specific task
        """
        db_task = self.get_task_by_id(task_id)

        if not db_task:
            return False

        self.session.delete(db_task)
        self.session.commit()

        return True

    def get_task_stats(self) -> dict:
        """
        Get statistics for all tasks
        """
        # Total tasks
        total_statement = select(func.count(Task.id))
        total = self.session.exec(total_statement).one()

        # Completed tasks
        completed_statement = select(func.count(Task.id)).where(Task.status == "completed")
        completed = self.session.exec(completed_statement).one()

        # Overdue tasks
        from sqlalchemy import and_
        overdue_statement = select(func.count(Task.id)).where(
            and_(
                Task.due_date < datetime.utcnow(),
                Task.status == "active"
            )
        )
        overdue = self.session.exec(overdue_statement).one()

        return {
            "total": total,
            "completed": completed,
            "overdue": overdue
        }