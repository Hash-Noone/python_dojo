"""
Drill 11: Retry on Exception
Module: 04-decorators-and-closures
"""
from functools import wraps


def retry(max_attempts: int = 3, exceptions: tuple = (Exception,)) -> callable:
    """
    Parametric decorator retrying execution up to max_attempts on caught exceptions.
    """
    # TODO: Implement retry loop
    def forward_result(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args,**kwargs):
            attempts = 1
            while True:
                try:
                    return func(*args,**kwargs)
                except exceptions:
                    if attempts >= max_attempts:
                        raise
                attempts += 1
        return wrapper
    return forward_result
