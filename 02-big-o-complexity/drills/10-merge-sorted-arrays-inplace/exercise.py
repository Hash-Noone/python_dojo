"""
Drill 10: In-Place Sorted Array Merge
Module: 02-big-o-complexity
"""


def merge_inplace(nums1: list[int], m: int, nums2: list[int], n: int) -> None:
    """
    Merges nums2 into nums1 in-place in O(m + n) time and O(1) space.
    """
    # TODO: Implement backwards three-pointer placement
    i = m-1
    j = m+n-1
    k = n-1
    while k >= 0:
        if i < 0:
            nums1[j] = nums2[k]
            k -= 1
            j -= 1
        elif nums1[i] > nums2[k]:
            nums1[j] = nums1[i]
            i -= 1
            j -= 1
        else:
            nums1[j] = nums2[k]
            k -= 1
            j -= 1
           