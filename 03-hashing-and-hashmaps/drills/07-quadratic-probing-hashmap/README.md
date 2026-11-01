# Drill 07: Quadratic Probing Hash Map 📐

## Purpose
Mitigate **primary clustering** by replacing linear $+1$ increments with a quadratic step function:
$$\text{index}(step) = (h(k) + step^2) \pmod C$$

---

## Mental Model
In linear probing, collisions form contiguous clumps of occupied slots called **primary clustering**. Any key that hashes anywhere into that cluster is forced to traverse the entire cluster, making it grow even larger.

Quadratic probing jumps further and further away on each collision:
- Step 0: $h(k)$
- Step 1: $h(k) + 1$
- Step 2: $h(k) + 4$
- Step 3: $h(k) + 9$
- Step 4: $h(k) + 16$

---

## Instructions
In `exercise.py`, implement `QuadraticProbingHashMap` using $step^2$ sequence.
