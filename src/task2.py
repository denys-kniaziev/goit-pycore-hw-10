"""
Task 2: Monte Carlo Integration

Numerical integration using Monte Carlo method and comparison with analytical/scipy results.
Function: f(x) = x^2, integration bounds: [0, 2]
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi
import random
import time


def f(x):
    """Function to integrate: f(x) = x^2"""
    return x ** 2


def monte_carlo_integration(func, a, b, num_points):
    """
    Calculate definite integral using Monte Carlo method.
    
    Args:
        func: Function to integrate
        a: Lower bound
        b: Upper bound
        num_points: Number of random points to generate
        
    Returns:
        float: Estimated integral value
    """
    # Generate random points in the rectangle [a,b] x [0,max_y]
    max_y = max(func(a), func(b))  # For x^2, max is at the boundary
    if a >= 0:
        max_y = func(b)  # x^2 is increasing for x >= 0
    elif b <= 0:
        max_y = func(a)  # x^2 is decreasing for x <= 0
    else:
        max_y = max(func(a), func(b))
    
    points_under_curve = 0
    
    for _ in range(num_points):
        x = random.uniform(a, b)
        y = random.uniform(0, max_y)
        
        if y <= func(x):
            points_under_curve += 1
    
    # Area = (width * height) * (fraction of points under curve)
    area = (b - a) * max_y * (points_under_curve / num_points)
    return area


def analytical_integration(a, b):
    """
    Analytical solution for integral of x^2.
    Integral of x^2 = x^3/3
    """
    return (b**3 / 3) - (a**3 / 3)


def plot_function_and_area(a, b):
    """Create a plot showing the function and integration area."""
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot function
    ax.plot(x, y, 'r', linewidth=2, label='f(x) = x²')
    
    # Fill area under curve
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3, label='Integration area')
    
    # Set limits and labels
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(0, max(y) + 0.1)
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    
    # Add integration bounds
    ax.axvline(x=a, color='gray', linestyle='--', alpha=0.7)
    ax.axvline(x=b, color='gray', linestyle='--', alpha=0.7)
    ax.set_title(f'Integration of f(x) = x² from {a} to {b}')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


def compare_methods(a, b, point_counts):
    """
    Compare Monte Carlo method with analytical and scipy results.
    
    Args:
        a: Lower integration bound
        b: Upper integration bound  
        point_counts: List of point counts to test Monte Carlo with
    """
    print("Monte Carlo Integration Comparison")
    print("=" * 60)
    print(f"Function: f(x) = x²")
    print(f"Integration bounds: [{a}, {b}]")
    print()
    
    # Calculate reference values
    analytical_result = analytical_integration(a, b)
    scipy_result, scipy_error = spi.quad(f, a, b)
    
    print(f"Analytical result: {analytical_result:.10f}")
    print(f"SciPy quad result: {scipy_result:.10f} (error: {scipy_error:.2e})")
    print()
    
    print(f"{'Points':<12} {'MC Result':<15} {'Error vs Analytical':<20} {'Error vs SciPy':<15} {'Time (s)':<10}")
    print("-" * 80)
    
    for num_points in point_counts:
        start_time = time.time()
        mc_result = monte_carlo_integration(f, a, b, num_points)
        execution_time = time.time() - start_time
        
        error_analytical = abs(mc_result - analytical_result)
        error_scipy = abs(mc_result - scipy_result)
        
        print(f"{num_points:<12} {mc_result:<15.6f} {error_analytical:<20.6f} {error_scipy:<15.6f} {execution_time:<10.4f}")
    
    print()
    print("Accuracy Analysis:")
    print("-" * 40)
    
    # Test multiple runs with highest point count for statistical analysis
    max_points = max(point_counts)
    results = []
    for _ in range(10):
        results.append(monte_carlo_integration(f, a, b, max_points))
    
    mean_result = np.mean(results)
    std_result = np.std(results)
    
    print(f"10 runs with {max_points} points:")
    print(f"Mean result: {mean_result:.6f}")
    print(f"Standard deviation: {std_result:.6f}")
    print(f"Mean error vs analytical: {abs(mean_result - analytical_result):.6f}")


if __name__ == "__main__":
    # Integration parameters
    a, b = 0, 2
    
    # Create visualization
    print("Generating plot...")
    plot_function_and_area(a, b)
    
    # Test different numbers of Monte Carlo points
    point_counts = [1000, 10000, 100000, 500000, 1000000]
    
    # Compare methods
    compare_methods(a, b, point_counts)