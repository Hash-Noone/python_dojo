"""
Drill 01: Duplicate Detection & The 3 Classical Trade-offs
Module: 02-big-o-complexity
"""


def has_duplicate_quadratic(items: list) -> bool:
    """
    Checks for duplicates in O(n^2) time and O(1) space.
    """
    return True if [i for i in items if items.count(i) > 1] else False
    # return True if any( j == items[i]  for i in range(len(items[:-1])) for j in items[i:] ) else False

def has_duplicate_hash(items: list) -> bool:
    """
    Checks for duplicates in expected O(n) time and O(n) space.
    """
    dic = {}
    for i in items:
        dic[i] = dic.get(i,0) + 1
        if dic[i] > 1:
            return True
    return False


def has_duplicate_sorted(items: list) -> bool:
    """
    Checks for duplicates in O(n log n) time using sorting and adjacent comparison.
    """
    items.sort()
    for i in range(1, len(items)):
        if items[i -1] == items[i]:
            return True
    return False
