"""
Drill 08: Pure Recursive Binary Search
Module: 01-recursion
"""


def binary_search(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    """
    Recursively searches for target in sorted arr using binary search pointers.

    Args:
        arr (list[int]): Sorted list of integers.
        target (int): Integer to find.
        low (int): Lower bound index.
        high (int | None): Upper bound index.

    Returns:
        int: Index of target if found, else -1.

    Raises:
        TypeError: If inputs are invalid types.
    """
    if not isinstance(arr,list) or isinstance(target,bool) or not isinstance(target,int):
         raise TypeError
    if not arr:
         return -1    
    if high is None:
         high = len(arr)-1
    mid = (high + low)//2
    if arr[mid] == target:
        return mid
    if low > high:
         return -1
    if arr[mid] > target:
        return binary_search(arr,target,low,mid-1)
    return binary_search(arr,target,mid+1,high)
