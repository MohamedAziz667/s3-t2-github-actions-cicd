def add_task_points(current: int, delta: int) -> int:
    if delta < 0:
        raise ValueError("delta must be non-negative")
    return current + delta
