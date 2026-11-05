"""
Drill 08: Intersection of Two Arrays
Module: 02-big-o-complexity
"""


def intersection(a: list, b: list) -> list:
    """
    Returns unique elements present in both a and b in O(len(a) + len(b)) time.
    """
    # TODO: Implement O(m + n) set-based intersection
    return list(set(a).intersection(set(b)))
