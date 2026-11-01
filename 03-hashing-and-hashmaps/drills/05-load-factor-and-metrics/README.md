# Drill 05: Load Factor & Distribution Metrics 📊

## Purpose
Implement load factor tracking and bucket statistics to understand performance thresholds.

---

## Mental Model
The load factor $\alpha$ is the ratio of stored items to available slots:
$$\alpha = \frac{n}{k} = \frac{\text{size}}{\text{capacity}}$$

- When $\alpha \le 0.70$, most buckets have 0 or 1 item.
- When $\alpha > 1.0$, collisions are guaranteed and searches slow down.

---

## Instructions
Enhance `ChainingHashMap` in `exercise.py` with:
- `load_factor(self) -> float`: Returns `round(len(self) / self.capacity, 4)`.
- `bucket_stats(self) -> dict`: Returns:
  ```python
  {
      "empty_buckets": int,
      "max_bucket_length": int,
      "collision_rate": float  # percentage of stored items beyond index 0 in buckets
  }
  ```
