"""
Drill 09: Boyer-Moore Majority Vote
Module: 02-big-o-complexity
"""


def majority_element(nums: list[int]) -> int:
    """
    Finds the majority element in O(n) time and O(1) space.
    """
    # TODO: Implement Boyer-Moore candidate & count tracking
    cand, count = 0, 0
    for num in nums:
        cand = num if count == 0 else cand
        count += 1 if cand == num else -1
    return cand 