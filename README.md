# Python Dojo

## Overview

Python Dojo is a hands-on curriculum for Python fluency, algorithms, and language internals. It combines 80 drills across four modules with worked solutions and a final capstone assessment.

## Curriculum

| Module | Topic | Core Focus | Drills |
| :--- | :--- | :--- | :--- |
| [`01-recursion`](01-recursion/README.md) | Recursion & the call stack | Base cases, frames, tree recursion, backtracking, memoization | 20 drills |
| [`02-big-o-complexity`](02-big-o-complexity/README.md) | Algorithmic complexity | Time and auxiliary space, loop growth, amortized cost, trade-offs | 20 drills |
| [`03-hashing-and-hashmaps`](03-hashing-and-hashmaps/README.md) | Hash maps under the hood | Hash functions, modulo slots, separate chaining, collision handling | 20 drills |
| [`04-decorators-and-closures`](04-decorators-and-closures/README.md) | Decorators & closures | First-class functions, decoration time vs. call time, wrappers, state | 20 drills |
| [`05-elite-challenge-arena`](05-elite-challenge-arena/README.md) | Final assessment | A 100-mark assessment on all four topics, with coding and written questions | Capstone |

## Tech Stack

- Python 3 and standard-library `unittest`
- No external packages required

## How to Practice

Each module follows this layout:

```text
module-name/
├── README.md                      <-- Deep conceptual guide & mental models
├── drills/
│   └── 01-drill-name/
│       ├── README.md              <-- Problem statement, constraints & examples
│       ├── exercise.py            <-- Starter stub (write your solution here)
│       └── test_exercise.py       <-- Rigorous test suite (unit tests & edge cases)
└── solutions/
    └── 01-drill-name/
        ├── solution.py            <-- Pedagogical, fully commented solution
        └── explanation.md         <-- Deep dive into time, space & alternate approaches
```

1. **Read and trace.** Start with the module guide, then read the drill's `README.md`. Trace the logic before coding; for recursion, draw the calls and return values.
2. **Implement.** Write your answer in `exercise.py`. Follow the drill's restrictions on shortcuts such as `dict`, `set`, `sum()`, or `sorted()`, and check applicable edge cases such as zero, negative numbers, or empty inputs.
3. **Test and compare.** Run `test_exercise.py` from inside the drill directory. For example, from the repository root:

```bash
(cd 01-recursion/drills/01-countdown-sum && python3 test_exercise.py)
```

Tests can fail on unfinished exercises. Once yours pass, compare your implementation with the matching `solutions/` entry for style, complexity, and edge cases.

After the four modules, follow the [capstone instructions](05-elite-challenge-arena/README.md). Complete both the coding and written questions, then run the automated checks for the coding tasks:

```bash
(cd 05-elite-challenge-arena && python3 test_assessment.py)
```

## Why This Project Exists

Writing these algorithms and data structures yourself helps you explain what Python is doing: how calls unwind, how time and space costs grow, how hash tables handle collisions, and how closures retain state.
