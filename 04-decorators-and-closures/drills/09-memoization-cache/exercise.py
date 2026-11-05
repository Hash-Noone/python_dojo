"""
Drill 09: Memoization Cache Decorator
Module: 04-decorators-and-closures
"""
from functools import wraps


def memoize(func: callable) -> callable:
    """
    Decorator caching results for positional arguments in wrapper.cache.
    """
    # TODO: Implement memoization decorator
    mem = {}
    @wraps(func)
    def wrapper(args):
        if (args) in mem:
            return mem[args]
        mem[args] = func(args)
        return mem[args]
    return wrapper
