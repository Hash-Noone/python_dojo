# 05 - Elite Beginner Challenge: The Final Capstone Arena 🥋

> **Suggested Time:** 90–120 minutes  
> **Total Marks:** 100 marks  
> **Environment:** Python 3 (Pure Standard Library. No external packages.)  

---

## 🎯 Purpose

This capstone assessment tests whether you can **read, reason about, write, test, and explain Python** from first principles—not merely recite syntax or memorize definitions. 

You have trained through the four foundational pillars:
1. `01-recursion` (Call stacks, stack frames, unwinding)
2. `02-big-o-complexity` (Growth rates, space complexity, asymptotic trade-offs)
3. `03-hashing-and-hashmaps` (Under the hood of dicts, hashing math, collision resolution)
4. `04-decorators-and-closures` (Closures, first-class functions, decoration time vs call time)

Now, this arena combines all four under exam constraints.

---

## ⚖️ Assessment Rules

1. **No External Packages**: Use pure standard library Python only.
2. **First Principles**: Do not use built-in shortcuts when a question forbids them (`dict` / `set` in Quest 3; `for`, `while`, `sum()`, or comprehensions in Quest 1-D).
3. **Reasoning Matters**: Correct code with no conceptual understanding earns only partial credit. Provide clear, precise explanations in the structured answer sections.
4. **Automated Verification**: For all coding deliverables (Quest 1-B/D, Quest 3-C, Quest 4-C/D), an automated test harness is provided in `test_assessment.py`.

---

## 📊 Marking Guide

| Quest | Assessment Area | Marks | File |
| :--- | :--- | :---: | :--- |
| **QUEST 1** | Recursion & The Call Stack | 20 | [`quest-1-recursion.py`](quest-1-recursion.py) |
| **QUEST 2** | Big O Complexity & Trade-Offs | 25 | [`quest-2-big-o.py`](quest-2-big-o.py) |
| **QUEST 3** | Hashing & Collision Handling | 25 | [`quest-3-hash-map.py`](quest-3-hash-map.py) |
| **QUEST 4** | Closures & Decorators | 20 | [`quest-4-decorators.py`](quest-4-decorators.py) |
| **QUEST 5** | Reflection & Debugging | 10 | [`quest-5-reflection.md`](quest-5-reflection.md) |
| **TOTAL** | | **100** | |

### Score Interpretation
- **90–100**: Production-ready mastery. You understand how Python executes at a low level.
- **75–89**: Solid engineering foundation with minor edge-case gaps.
- **60–74**: Competent with standard patterns, but requires deeper tracing under pressure.
- **Below 60**: Revisit the corresponding module drills and redraw stack frames/memory layouts.

---

## 🚀 How to Take the Assessment

1. Clone/navigate to `05-elite-challenge-arena/`.
2. Complete each file in order:
   - Fill in your written reasoning and code implementations where prompted by `# TODO`.
3. Run the automated test runner to verify your code implementations:
   ```bash
   python test_assessment.py
   ```
4. Review your written conceptual answers against the reference rubrics in your mind.
