"""
Solution for Drill 11: Two Sum One Pass
"""

def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i
    return None
