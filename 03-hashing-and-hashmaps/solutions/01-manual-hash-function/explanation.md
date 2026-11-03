# Explanation: Drill 01 — Manual Hash Function

### The Mechanics
1. **Type Checking**: We ensure `key` is a `str` and `capacity` is a positive `int`. In Python, `isinstance(True, int)` evaluates to `True`, so explicit check against `bool` is best practice for strict integer typing.
2. **ASCII Summation**: `ord(c)` returns the Unicode code point of character `c`. Summing these values reduces arbitrary variable-length text into a single integer.
3. **Compression (`% capacity`)**: By taking the remainder modulo `capacity`, any integer $N$ is mapped strictly into the range $[0, \text{capacity} - 1]$.

### Complexity
- **Time Complexity**: $O(L)$ where $L$ is the length of `key` (we visit each character once).
- **Space Complexity**: $O(1)$ auxiliary memory.
