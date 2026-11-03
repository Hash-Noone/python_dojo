"""
Solution for Drill 14: Longest Consecutive Sequence
"""

def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    max_streak = 0

    for num in num_set:
        # Only start counting if num is the beginning of a sequence
        if num - 1 not in num_set:
            current = num
            streak = 1
            while current + 1 in num_set:
                current += 1
                streak += 1
            if streak > max_streak:
                max_streak = streak

    return max_streak
