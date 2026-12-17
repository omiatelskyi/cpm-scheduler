# CPM Scheduler

Critical Path Method (CPM, метод критического пути) scheduling for
engineering and construction projects: forward and backward pass,
early and late dates, total float, and the critical path.

## Usage
```python
from cpm import Task, schedule
tasks = [
    Task("A", "Mobilise", 3),
    Task("B", "Foundations", 5, ["A"]),
    Task("C", "Steelwork", 4, ["B"]),
    Task("D", "Fit-out", 6, ["B"]),
    Task("E", "Commissioning", 2, ["C", "D"]),
]
r = schedule(tasks)
print(r.project_duration, r.critical_path)
for row in r.rows: print(row)
```

## Tests
```bash
python -m unittest discover -v
```

## Author
Oleksii Miatelskyi — Project Management & Systems Engineering, Port Alberni, BC, Canada.
