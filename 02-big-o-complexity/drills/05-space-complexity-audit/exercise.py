"""
Drill 05: Space Complexity Audit
Module: 02-big-o-complexity
"""


def reverse_with_allocation(nums: list) -> list:
    """
    Returns a new reversed list in O(n) time and O(n) auxiliary space.
    """
    return nums[::-1]


def reverse_in_place(nums: list) -> None:
    """
    Reverses nums in-place in O(n) time and O(1) auxiliary space using two pointers.
    """
    left = 0
    right = len(nums)-1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    
