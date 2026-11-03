"""
Solution for Drill 02: Collision Detection & Pigeonhole Principle
"""

def analyze_collisions(keys: list[str], capacity: int = 7) -> dict:
    if not isinstance(keys, list):
        raise TypeError("Keys must be a list")
    for k in keys:
        if not isinstance(k, str):
            raise TypeError("All keys must be strings")
    if not isinstance(capacity, int) or isinstance(capacity, bool):
        raise TypeError("Capacity must be an integer")
    if capacity <= 0:
        raise ValueError("Capacity must be positive")

    slots = {i: [] for i in range(capacity)}
    collision_count = 0

    for key in keys:
        idx = sum(ord(c) for c in key) % capacity
        if len(slots[idx]) > 0:
            collision_count += 1
        slots[idx].append(key)

    max_bucket_depth = max((len(bucket) for bucket in slots.values()), default=0)

    return {
        "slots": slots,
        "collision_count": collision_count,
        "max_bucket_depth": max_bucket_depth,
    }
