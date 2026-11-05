"""
Drill 07: Fibonacci with Memoization
Module: 01-recursion
"""


def fibonacci(n: int, memo: dict | None = None) -> int:
    """
    Recursively computes the n-th Fibonacci number using memoization.

    Args:
        n (int): Non-negative integer.
        memo (dict | None): Optional dictionary caching previous results.

    Returns:
        int: The n-th Fibonacci number.

    Raises:
        ValueError: If n < 0.
        TypeError: If n is not an integer.
    """
    if not isinstance(n,int) or isinstance(n,bool):
         raise TypeError    
    if n < 0:
        raise ValueError("n must be non-negative")

    if memo is None:
        memo = {0:0,1:1,2:1}
    if n in memo:
        return memo[n]
    memo[n] = fibonacci(n-1,memo) + fibonacci(n-2,memo)
    return memo[n] 

print(fibonacci("a"))
    
