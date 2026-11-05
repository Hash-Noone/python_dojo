"""
Drill 14: Generate All Subsets
Module: 01-recursion
"""


def subsets(nums: list[int], index: int = 0) -> list[list[int]]:
    """
    Recursively generates all subsets of nums using include/exclude branches.

    Args:
        nums (list[int]): List of unique integers.
        index (int): Current element index being decided.

    Returns:
        list[list[int]]: List of all subsets.
    """
    return [[]] if index == len(nums) else [[nums[index]]+ s for s in subsets(nums, index+1)] + subsets(nums, index+1)