# Explanation: Drill 05 — Load Factor and Metrics

### Why Telemetry Matters
When designing production systems, monitoring your load factor and bucket distribution exposes:
1. **Hash function pathology**: If `empty_buckets` is high while `max_bucket_length` is also high, your hash function is clumping keys rather than distributing them uniformly.
2. **Resize threshold**: When $\alpha > 0.7$, the collision rate spikes rapidly. This signals the table to trigger a dynamic resize.
