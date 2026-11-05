"""
Drill 08: Execution Timer Decorator
Module: 04-decorators-and-closures
"""
import time
from functools import wraps

from _collections_abc import Callable


def time_execution(func: Callable) -> Callable:
    """
    Decorator timing function execution and storing in wrapper.last_duration.
    """
    # TODO: Implement execution timer wrapper
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        wrapper.last_duration = time.perf_counter() - start
        return result
    return wrapper

