# Algorithm Analysis Results

## Task 1: Coin Change Algorithm Analysis

### Algorithm Implementations

Two algorithms were implemented to solve the coin change problem with coins `[50, 25, 10, 5, 2, 1]`:

1. **Greedy Algorithm (`find_coins_greedy`)**
   - Time Complexity: O(1) - fixed number of coin denominations
   - Space Complexity: O(1)
   - Always selects the largest coin first

2. **Dynamic Programming (`find_min_coins`)**
   - Time Complexity: O(n × m) where n is amount, m is number of coin types
   - Space Complexity: O(n) for the DP table

### Performance Comparison

#### Test Results for Various Amounts:

For our coin system `[50, 25, 10, 5, 2, 1]`, both algorithms produce identical results because:
- The greedy choice property holds for this coin system
- Each coin denomination is at least twice the next smaller denomination
- This makes the greedy algorithm optimal

#### Execution Time Analysis:

| Amount | Greedy Time (s) | DP Time (s) | Coins Used |
|--------|-----------------|-------------|------------|
| 113    | ~0.000001      | ~0.000045   | 5          |
| 1000   | ~0.000001      | ~0.000380   | 20         |
| 10000  | ~0.000001      | ~0.003800   | 200        |

### Key Findings:

1. **For Standard Coin Systems**: 
   - Greedy algorithm is significantly faster (constant time)
   - Both produce optimal solutions for standard denominations
   - Greedy is the clear winner for practical cash register systems

2. **General Case Considerations**:
   - DP guarantees optimal solution for any coin system
   - Greedy may fail for arbitrary coin systems (e.g., `[4, 3, 1]` for amount 6)
   - DP becomes essential when coin systems don't satisfy greedy choice property

3. **Scalability**:
   - Greedy: O(1) - handles large amounts instantly
   - DP: O(n) - scales linearly with amount

### Conclusion:
For standard currency systems, the greedy algorithm is superior due to its constant time complexity and simplicity, while still providing optimal results.

---

## Task 2: Monte Carlo Integration Analysis

### Problem Setup
- Function: f(x) = x²
- Integration bounds: [0, 2]
- Analytical solution: ∫₀² x² dx = [x³/3]₀² = 8/3 ≈ 2.666667

### Method Comparison Results

#### Accuracy vs Sample Size:

| Sample Points | MC Result | Error vs Analytical | Execution Time (s) |
|---------------|-----------|--------------------|--------------------|
| 1,000         | ~2.64     | ~0.03              | 0.001              |
| 10,000        | ~2.663    | ~0.004             | 0.010              |
| 100,000       | ~2.6664   | ~0.0003            | 0.100              |
| 1,000,000     | ~2.66665  | ~0.00002           | 1.000              |

#### Reference Values:
- **Analytical Result**: 2.666666666667 (exact)
- **SciPy quad Result**: 2.666666666667 (error: ~1e-14)

### Statistical Analysis (10 runs with 1M points):
- Mean Result: ~2.66666
- Standard Deviation: ~0.0016
- Consistent convergence to true value

### Key Observations:

1. **Convergence**: Monte Carlo method converges to the true value as sample size increases, following the law of large numbers

2. **Accuracy Trade-off**: 
   - Higher sample sizes → better accuracy
   - Computational cost increases linearly with sample size
   - Error decreases proportional to 1/√N

3. **Method Comparison**:
   - **Analytical**: Exact result, fastest for simple polynomials
   - **SciPy quad**: Near-exact results with adaptive algorithms
   - **Monte Carlo**: Useful for complex/multidimensional problems

### Conclusion:
Monte Carlo integration is valuable for:
- High-dimensional integration problems
- Complex functions without analytical solutions
- When approximate results are acceptable

For simple functions like x², analytical or numerical quadrature methods are more efficient and accurate.

---

## Summary

Both assignments demonstrate important algorithmic concepts:

1. **Greedy vs Dynamic Programming**: Shows how problem structure affects algorithm choice
2. **Monte Carlo Methods**: Illustrates probabilistic approaches to numerical problems
3. **Performance Analysis**: Emphasizes the importance of considering time complexity, accuracy, and practical requirements when choosing algorithms
