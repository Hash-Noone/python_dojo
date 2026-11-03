"""MASTER SOLUTION: Quest 4 — Decorators: Wrap Behavior Without Breaking It (20 Marks)"""

from functools import wraps

# ==============================================================================
# PART A: Predict Output (5 Marks)
# ==============================================================================
PART_A_PREDICTION = """
Printed lines in exact chronological order:

Line 1: Decorator is running
Line 2: Program started
Line 3: Before function
Line 4: Multiplying
Line 5: After function
Line 6: Answer: 12

Why "Decorator is running" prints first:
- Decorator execution happens at *decoration time* (when Python parses and compiles the function definition), NOT at *call time*.
- The statement `@announce def multiply(...)` is syntactic sugar for:
    multiply = announce(multiply)
  This executes `announce()` immediately when the module loads, before `print("Program started")` is reached.
"""

# ==============================================================================
# PART B: Explain the Anatomical Parts (5 Marks)
# ==============================================================================
PART_B_EXPLANATION = """
1. What @announce does:
   - Syntactic sugar for re-binding the function identifier to the result of calling the decorator:
     `multiply = announce(multiply)`.

2. What wrapper is:
   - A closure function defined inside the decorator that captures the original `func` in its enclosing lexical scope. It executes wrapper logic and delegates to `func`.

3. Why *args and **kwargs are essential:
   - Variadic argument forwarding allows the decorator to be universally applied to functions with ANY parameter signature (0 args, 1 arg, positional, or keyword args) without hardcoding parameters.

4. Why returning result matters:
   - Functions produce return values. If the wrapper executes `func(*args, **kwargs)` but does not `return` that outcome, the caller receives `None` (Python's default return value for a function without a return statement).
"""

# ==============================================================================
# PART C: Repair a Bug (5 Marks)
# ==============================================================================
def fixed_logger(func):
    """Corrected decorator that captures and forwards the original return value."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        result = func(*args, **kwargs)
        return result
    return wrapper

# ==============================================================================
# PART D: Implement count_calls Decorator (5 Marks)
# ==============================================================================
def count_calls(func):
    """Decorator that tracks invocations via a .calls attribute on the function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper
