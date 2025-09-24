"""
Task 1: Coin Change Problem

Implementation of coin change algorithms using greedy and dynamic programming approaches.
Available coins: [50, 25, 10, 5, 2, 1]
"""

import time


def find_coins_greedy(amount):
    """
    Greedy algorithm for coin change problem.
    Always selects the largest possible coin first.
    
    Args:
        amount (int): The amount to make change for
        
    Returns:
        dict: Dictionary with coin denominations as keys and counts as values
    """
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin
    
    return result


def find_min_coins(amount):
    """
    Dynamic programming solution for coin change problem.
    Finds the minimum number of coins to make the given amount.
    
    Args:
        amount (int): The amount to make change for
        
    Returns:
        dict: Dictionary with coin denominations as keys and counts as values
    """
    coins = [50, 25, 10, 5, 2, 1]
    
    # dp[i] stores minimum coins needed for amount i
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    # parent[i] stores which coin was used to reach amount i
    parent = [-1] * (amount + 1)
    
    # Fill dp table
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                parent[i] = coin
    
    # Reconstruct solution
    result = {}
    current = amount
    
    while current > 0:
        coin_used = parent[current]
        result[coin_used] = result.get(coin_used, 0) + 1
        current -= coin_used
    
    return result


def compare_algorithms(test_amounts):
    """
    Compare performance of greedy vs dynamic programming algorithms.
    
    Args:
        test_amounts (list): List of amounts to test
    """
    print("Coin Change Algorithm Comparison")
    print("=" * 50)
    print(f"{'Amount':<8} {'Greedy Time':<15} {'DP Time':<15} {'Greedy Coins':<15} {'DP Coins':<10}")
    print("-" * 70)
    
    for amount in test_amounts:
        # Test greedy algorithm
        start_time = time.time()
        greedy_result = find_coins_greedy(amount)
        greedy_time = time.time() - start_time
        greedy_count = sum(greedy_result.values())
        
        # Test dynamic programming
        start_time = time.time()
        dp_result = find_min_coins(amount)
        dp_time = time.time() - start_time
        dp_count = sum(dp_result.values())
        
        print(f"{amount:<8} {greedy_time:<15.6f} {dp_time:<15.6f} {greedy_count:<15} {dp_count:<10}")
        
        if amount <= 113:  # Show details for smaller amounts
            print(f"  Greedy: {greedy_result}")
            print(f"  DP:     {dp_result}")
            print()


if __name__ == "__main__":
    # Test cases
    test_amounts = [113, 50, 87, 999, 1000, 5000, 10000]
    
    print("Testing both algorithms with various amounts:")
    compare_algorithms(test_amounts)
    
    # Specific test for amount 113 as mentioned in requirements
    print("\nDetailed example for amount 113:")
    greedy_113 = find_coins_greedy(113)
    dp_113 = find_min_coins(113)
    
    print(f"Greedy result: {greedy_113}")
    print(f"DP result: {dp_113}")
    print(f"Total coins - Greedy: {sum(greedy_113.values())}, DP: {sum(dp_113.values())}")