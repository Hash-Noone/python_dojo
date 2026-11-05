"""
Drill 03: Dependent Nested Loop Counting
Module: 02-big-o-complexity
"""


def count_unique_pairs(items: list) -> tuple[list[tuple], int]:
    """
    Generates all unique index-ordered pairs and returns (pairs, comparisons_count).
    """
    result = []
    for i in range(len(items)):
        for j in items[i+1:]:
            result.append((items[i],j))
    return result, len(result)
