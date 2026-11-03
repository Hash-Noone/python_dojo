"""
Solution for Drill 15: Subarray Sum Equals K
"""

def subarray_sum(nums: list[int], k: int) -> int:
    count = 0
    running_sum = 0
    prefix_counts = {0: 1} # Base case: a prefix sum of 0 has occurred once

    for num in nums:
        running_sum += num
        diff = running_sum - k
        if diff in prefix_counts:
            count += prefix_counts[diff]
        prefix_counts[running_sum] = prefix_counts.get(running_sum, 0) + 1

    return count
