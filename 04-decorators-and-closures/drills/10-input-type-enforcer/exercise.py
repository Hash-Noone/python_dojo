"""
Drill 10: Input Type Enforcer
Module: 04-decorators-and-closures
"""
from functools import wraps


def enforce_types(*expected_types) -> callable:
    """
    Parametric decorator enforcing types of positional arguments.
    """
    # TODO: Implement type enforcement decorator
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args):
            for arg, expected_type in zip((args),(expected_types)):
                if type(arg) != expected_type:
                    raise TypeError
            return func(*args)
        return wrapper
    return decorator

