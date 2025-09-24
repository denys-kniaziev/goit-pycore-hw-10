# Woolf University. Basic Algorithms and Data Structures Course. Homework – Greedy, Dynamic and Randomized Algorithms

## Overview

This assignment covers coin change algorithms and numerical integration using the Monte Carlo method.

---

## Task 1 – Coin Change Problem

### Description

We have a set of coins: `[50, 25, 10, 5, 2, 1]`. You must implement a system for a cash register that determines the optimal way to give change.

### Requirements

1. **Greedy Algorithm – `find_coins_greedy(sum)`**

   * Takes the change amount.
   * Always selects the largest possible coin first.
   * Returns a dictionary of coins and their counts.
   * Example: for 113 → `{50: 2, 10: 1, 2: 1, 1: 1}`.

2. **Dynamic Programming – `find_min_coins(sum)`**

   * Finds the minimum number of coins to make the sum.
   * Uses dynamic programming.
   * Returns a dictionary of coins and their counts.
   * Example: for 113 → `{50: 2, 10: 1, 2: 1, 1: 1}`.

3. **Comparison**

   * Compare efficiency of greedy vs dynamic algorithms.
   * Discuss execution time (Big-O) and performance for large sums.
   * Highlight scenarios where one algorithm outperforms the other.

### Evaluation Criteria

* Correct greedy and dynamic implementations.
* Meaningful performance comparison.
* Clear and concise conclusions.

---

## Task 2 – Monte Carlo Integration

### Description

Use the Monte Carlo method to compute the definite integral of a chosen function.

### Requirements

1. **Integration Setup**

   * Choose a function, e.g., `f(x) = x²`.
   * Define integration limits, e.g., `[0, 2]`.
   * Estimate the integral as the area under the curve using random sampling.

2. **Validation**

   * Compare the Monte Carlo result with the analytical result or with SciPy’s `quad` method.
   * Provide conclusions about accuracy and efficiency.

### Evaluation Criteria

* Correct application of Monte Carlo integration.
* Proper validation against exact or `quad` results.
* Clear explanation of accuracy and limitations.
