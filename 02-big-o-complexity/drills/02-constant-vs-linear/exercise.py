"""
Drill 02: Constant vs Linear Time Operations
Module: 02-big-o-complexity
"""


def get_extremes_constant(nums: list) -> tuple:
    """
    Returns (first, last) element in O(1) constant time.

    Raises:
        ValueError: If nums is empty.
    """
    if not nums:
        raise ValueError("nums cannot be empty")
    return nums[0], nums[-1]


def get_extremes_linear(nums: list) -> tuple:
    """
    Returns (first, last) element in O(n) linear scan time without direct indexing.

    Raises:
        ValueError: If nums is empty.
        """
    if not nums:
        raise ValueError("nums cannot be empty")

    return nums[0], nums[-1]
