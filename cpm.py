"""Critical Path Method scheduling."""
from dataclasses import dataclass, field

@dataclass
class Task:
    id: str; name: str; duration: float; predecessors: list = field(default_factory=list)

@dataclass
class ScheduleResult:
    project_duration: float; critical_path: list; rows: list

def schedule(tasks) -> ScheduleResult:
    by_id = {t.id: t for t in tasks}
    if len(by_id) != len(tasks): raise ValueError("duplicate task id")
    for t in tasks:
        for p in t.predecessors:
            if p not in by_id: raise ValueError(f"unknown predecessor {p}")
    successors = {t.id: [] for t in tasks}
    for t in tasks:
        for p in t.predecessors: successors[p].append(t.id)
    # topological order
    order, seen = [], set()
    def visit(tid, stack):
        if tid in stack: raise ValueError("cycle in network")
        if tid in seen: return
        for p in by_id[tid].predecessors: visit(p, stack | {tid})
        seen.add(tid); order.append(tid)
    for t in tasks: visit(t.id, set())
    es, ef = {}, {}
    for tid in order:
        t = by_id[tid]
        es[tid] = max((ef[p] for p in t.predecessors), default=0)
        ef[tid] = es[tid] + t.duration
    duration = max(ef.values()) if ef else 0
    ls, lf = {}, {}
    for tid in reversed(order):
        t = by_id[tid]
        lf[tid] = min((ls[s] for s in successors[tid]), default=duration)
        ls[tid] = lf[tid] - t.duration
    rows = []
    critical = []
    for tid in order:
        total_float = ls[tid] - es[tid]
        is_crit = abs(total_float) < 1e-9
        if is_crit: critical.append(tid)
        rows.append({"id": tid, "name": by_id[tid].name, "duration": by_id[tid].duration,
                     "ES": es[tid], "EF": ef[tid], "LS": ls[tid], "LF": lf[tid],
                     "float": total_float, "critical": is_crit})
    return ScheduleResult(duration, critical, rows)
