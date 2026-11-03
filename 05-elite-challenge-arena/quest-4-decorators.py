"""QUEST 4 — Decorators: Wrap Behavior Without Breaking It (20 Marks)

Learning Target:
    Understand function objects, decoration time vs call time,
    wrapper calls, arguments forwarding, and return values.

Given this snippet:
"""

def announce(func):
    print("Decorator is running")

    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result

    return wrapper


# ==============================================================================
# PART A: Predict Output (5 Marks)
# ==============================================================================
"""
Consider this code:

@announce
def multiply(a, b):
    print("Multiplying")
    return a * b

print("Program started")
answer = multiply(3, 4)
print("Answer:", answer)

Write every printed line in exact order before running the program.
Explain why the decorator's first print happens before "Program started".

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_A_PREDICTION = """
# TODO: Write the printed lines in exact order:
# 1. Line 1:
# 2. Line 2:
# 3. Line 3:
# 4. Line 4:
# 5. Line 5:
# 6. Line 6:
# Why "Decorator is running" prints first:
"""


# ==============================================================================
# PART B: Explain the Anatomical Parts (5 Marks)
# ==============================================================================
"""
Answer the following four questions:
1. What does the `@announce` syntactic sugar actually do behind the scenes?
2. What is `wrapper`?
3. Why are `*args` and `**kwargs` essential in practical decorators?
4. Why does returning `result` inside the wrapper matter?

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_B_EXPLANATION = """
# TODO: Write your answers here:
# 1. What @announce does:
# 2. What wrapper is:
# 3. Why *args, **kwargs are used:
# 4. Why returning result is critical:
"""


# ==============================================================================
# PART C: Repair a Bug (5 Marks)
# ==============================================================================
"""
A student wrote this buggy decorator:

def buggy_logger(func):
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        func(*args, **kwargs)   # <-- BUG HERE
    return wrapper

@buggy_logger
def add(x, y):
    return x + y

val = add(2, 3)
# val is None instead of 5!

Explain why val is None, and provide the corrected decorator below.
"""

def fixed_logger(func):
    """Corrected decorator that preserves return values."""
    # TODO: Implement fixed_logger
    pass


# ==============================================================================
# PART D: Implement count_calls Decorator (5 Marks)
# ==============================================================================
"""
Write count_calls, a decorator that tracks how many times a decorated
function is called.

Requirements:
- The count must persist across multiple calls.
- The wrapper must expose a `.calls` attribute on the decorated function containing the count.
- The original return value of the function must be returned intact.
- Both positional and keyword arguments must work seamlessly.

Example:
    @count_calls
    def greet(name):
        return f"Hello, {name}!"

    greet("Alice")
    greet("Bob")
    greet("Charlie")
    greet.calls -> 3
"""

from functools import wraps

def count_calls(func):
    """Decorator that counts function invocations via a .calls attribute."""
    # TODO: Implement count_calls
    pass
