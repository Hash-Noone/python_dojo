"""
Drill 13: Pascal Triangle Cell
Module: 01-recursion
"""


def pascal(row: int, col: int, memo: dict | None = None) -> int:
    """
    Recursively computes the value at (row, col) in Pascal's Triangle.

    Args:
        row (int): 0-based row index.
        col (int): 0-based column index.
        memo (dict | None): Cache dictionary for subproblem results.

    Returns:
        int: The cell value.
    """
    if col < 0 or col > row: 
        return 0
    if col == 0 or row == 0:
        return 1
    if row < 0: 
        raise ValueError
    if memo is None:
        memo = {}
    if (row, col) in memo:
        return memo[(row,col)]
    memo[(row,col)] = pascal(row - 1, col - 1, memo) + pascal(row - 1, col, memo)
    return memo[(row,col)]
    