from dataclasses import dataclass, field

@dataclass(order=True)
class Task:
    priority: int
    name: str = field(compare=False)
    done: bool = field(default=False, compare=False)

tasks = [Task(2, "write code"), Task(1, "plan"), Task(3, "ship")]
for task in sorted(tasks):
    print(task)
