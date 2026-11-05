"""
Drill 07: Two Sum Algorithmic Trade-offs
Module: 02-big-o-complexity
"""


def two_sum_hash(nums: list[int], target: int) -> tuple[int, int] | None:
    """
    Finds two indices whose values sum to target in O(n) time and O(n) space.
    """
    mapped = {}
    for index, num in enumerate(nums):
        if target - num in mapped:
            return mapped[target - num], index
        mapped[num] = index