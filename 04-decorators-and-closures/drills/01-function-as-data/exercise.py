"""
Drill 01: Functions as First-Class Citizens
Module: 04-decorators-and-closures
"""


def make_multiplier(factor: int) -> callable:
    """
    Returns a function that multiplies its argument by factor.
    """
    # TODO: Implement closure returning inner multiplier function
    return lambda x: factor * x


def apply_pipeline(data: list[int], operations: list[callable]) -> list[int]:
    """
    Applies a sequence of functional operations to each element in data.
    """
    # TODO: Pipe each element through operations list
    result = []
    for dat in data: 
        for operation in operations:
            dat = operation(dat)
        result.append(dat)
    return result