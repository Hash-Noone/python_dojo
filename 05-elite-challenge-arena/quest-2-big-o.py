"""QUEST 2 — Big O: Growth, Not Guesswork (25 Marks)

Learning Target:
    Connect Python operations and loops to time complexity, auxiliary space,
    and practical engineering trade-offs.

Each function checks whether a list contains a duplicate:
"""

def has_duplicate_a(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False


def has_duplicate_b(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False


def has_duplicate_c(items):
    items = sorted(items)
    for i in range(1, len(items)):
        if items[i] == items[i - 1]:
            return True
    return False


# ==============================================================================
# PART A: Analyze (9 Marks)
# ==============================================================================
"""
For each implementation, state:
1. Worst-case (or expected) time complexity.
2. Auxiliary space complexity.
3. Point to the specific operations in Python that create that cost.

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_A_ANALYSIS = """
# TODO: Fill in your analysis:
# 1. Implementation A:
#    - Time Complexity:
#    - Space Complexity:
#    - Operations creating cost:

# 2. Implementation B:
#    - Time Complexity:
#    - Space Complexity:
#    - Operations creating cost:

# 3. Implementation C:
#    - Time Complexity:
#    - Space Complexity:
#    - Operations creating cost:
"""


# ==============================================================================
# PART B: Predict Before Running (5 Marks)
# ==============================================================================
"""
Compare a list of 10,000 distinct integers with a list whose first two values are equal.
1. Which implementations can return early?
2. Which is likely to do the most work on 10,000 distinct values?
3. Explain why Big O is not an exact stopwatch.

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_B_PREDICTION = """
# TODO: Write your answers here:
# 1. Early returns:
# 2. Most work on distinct values:
# 3. Big O vs Wall-clock stopwatch:
"""


# ==============================================================================
# PART C: Correct the Misconception (5 Marks)
# ==============================================================================
"""
A student says:
"Implementation B is O(1) because set membership is O(1)."

Explain the exact difference between the expected cost of one set lookup
and the total cost of processing n items through the loop.

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_C_MISCONCEPTION = """
# TODO: Explain the flaw in the student's argument here:
"""


# ==============================================================================
# PART D: Make an Engineering Choice (6 Marks)
# ==============================================================================
"""
Choose an implementation for checking duplicates among millions of records in production.
Discuss:
1. Speed vs Memory trade-offs.
2. Sorting / Input mutation / Stability.
3. What collision-heavy hashing or hostile inputs could mean for hash sets.
4. Name a clear, explicit trade-off justifying your final recommendation.

[WRITE YOUR ANSWER IN THE STRING BELOW]
"""
PART_D_ENGINEERING_CHOICE = """
# TODO: Write your engineering decision and trade-off justification here:
"""
