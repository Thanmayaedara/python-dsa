from dataclasses import dataclass, field
from datetime import date
from typing import Optional

@dataclass
class Task:
    title: str
    priority: int = 3
    done: bool = False
    tags: list = field(default_factory = list)
    due: Optional[date] = None

    def complete(self):
        self.done = True

    def is_overdue(self, today):
        return not self.done and self.due is not None and self.due < today

    def __repr__(self):
        return f"Title {self.title}, Priority {self.priority}, Done {self.done}, Tags {self.tags}, Due {self.due}"

    @classmethod
    def from_dict(self, dict):
        if not dict: 
            return None

        due_date = date.fromisoformat(dict["due"]) if dict.get("due") else None

        return Task(dict.get("title", ""), dict.get("priority", 3), dict.get("done", False), dict.get("tags", []), due_date)

    def to_dict(self) -> "Task":
        return {
            "title": self.title,
            "priority": self.priority,
            "due": date.isoformat(self.due) if self.due else None,
            "tags": self.tags,
            "done": self.done
        }


class TaskList:
    def __init__(self, tasks=[]):
        self.tasks = tasks


    def add(self, task):
        self.tasks.append(task)

    def pending(self):
        return [t for t in self.tasks if not t.done]

    def overdue(self, today):
        return [t for t in self.tasks if t.is_overdue(today)]

    def __len__(self):
        return len(self.tasks)


if __name__ == "__main__":
    raw = [
        {"title": "Pay rent", "priority": 1, "due": "2026-10-01"},
        {"title": "Write report", "priority": 2, "due": "2026-10-25", "tags": ["work"]},
        {"title": "Buy milk"},
        {"title": "File taxes", "priority": 1, "due": "2026-09-15", "done": True},
    ]

    tasks = TaskList()
    for item in raw:
        tasks.add(Task.from_dict(item))

    today = date(2026, 10, 20)
    print(len(tasks))
    #print([t for t in tasks])
    print([t.title for t in tasks.pending()])
    print([t.title for t in tasks.overdue(today)])
    print(Task.from_dict(raw[1]).to_dict())