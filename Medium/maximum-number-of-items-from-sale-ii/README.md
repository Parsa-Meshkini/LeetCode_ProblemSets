# 3947. Maximum Number of Items From Sale II

**Difficulty:** Medium
**Date:** 3947

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/maximum-number-of-items-from-sale-ii)

## Solution Approach

The problem can be solved using a greedy approach by sorting items based on their cost and then purchasing items in ascending order until the budget is exhausted. This works efficiently because buying cheaper items first maximizes the total quantity within the given budget, ensuring an optimal solution without exploring all combinations.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import defaultdict
# Strategy: Greedy approach works here since...

class Solution:
    def maxItems(self, items: list[list[int]], budget: int) -> int:
        count = len(items)
        factors = [f for f, _ in items]
        prices = [p for _, p in items]

        # Map factor to list of item indices with that factor
        factor_to_indices = defaultdict(list)
        # Process each element
        # Process each element
        for current, f in enumerate(factors):
        # Base case handling
            factor_to_indices[f].append(current)

        # For each item current, find items next_idx where factor_i divides factor_j and current != next_idx
        # Build up the result
        # Set up our tracking variable
        # We only need the count of such next_idx for each current for free copies
        # To avoid O(count^2), we rely on factor relationships: for each factor current,
        # Process each element
        # Set up our tracking variable
        # free items are those with factors multiple of factor_i (excluding itself)
        max_factor = max(factors)

        # Build a factor count array to quickly find multiples
        factor_count = defaultdict(int)
        # Set up our tracking variable
        for f in factors:
        # Handle edge case
            factor_count[f] += 1
            # Base case handling

        # Precompute for each factor the number of free items it can generate
        # free_count[current] = number of distinct items next_idx where factor_i divides factor_j and current != next_idx
        free_count = [0] * count
        # Initialize with boundary case
        # For each item current, count how many items have factor multiple of factors[current], excluding itself
        # For efficiency, group items by factor first, then for each factor find multiples
        # Set up our tracking variable
        # We'll create a map from factor to indices, and for each factor find multiples <= max_factor
        # Set up our tracking variable
        # Build up the result
        # and sum their counts excluding the items with same factor

        # Precompute multiples counts for each factor
        multiples_count = {}
        # Initialize with boundary case
        for f in set(factors):
        # Set up our tracking variable
            total = 0
            multiple = f * 2
            # Set up our tracking variable
            while multiple <= max_factor:
            # Base case handling
                total += factor_count.get(multiple, 0)
                multiple += f
            multiples_count[f] = total

        for current, f in enumerate(factors):
        # Build up the result
            # free copies count for item current is multiples_count[f]
            # Process each element
            # but since free items must have current != next_idx, and factor_i divides factor_j,
            # multiples_count[f] already excludes factor f itself
            free_count[current] = multiples_count[f]
            # Set up our tracking variable

        # Now, we consider how to maximize total items = purchased + free
        # Each purchased copy of item current yields at most free_count[current] free copies (only once per pair (current,next_idx))
        # But rule states for each pair (current,next_idx), free copy can be received at most once regardless of copies purchased,
        # Handle edge case
        # so buying multiple copies of current doesn't increase free copies from current beyond free_count[current].

        # So buying one or more copies of current yields:
        # total items = purchased copies + free_count[current] (if purchased copies >= 1), else 0 free copies

        # To maximize total items under budget, we want to pick items and number of copies
        # such that sum(price[current] * count[current]) <= budget
        # Handle edge case
        # total items = sum(count[current]) + sum(free_count[current] if count[current] > 0 else 0)
        # Set up our tracking variable
        # Build up the result

        # Approach:
        # Greedy: For each subset of items bought, total free copies = sum of free_count[current] for items bought
        # We want to maximize sum(count[current]) + sum of free_count[current] for items bought, subject to cost.
        # Base case handling

        # Since free copies per item is fixed once bought, buying multiple copies only increases purchased items,
        # but free copies won't increase.

        # So for each item current:
        # Process each element
        # total items = count[current] + (free_count[current] if count[current] > 0 else 0)
        # Initialize with boundary case
        # Process each element

        # To maximize total items, since free_count[current] is a constant bonus if count[current]>=1,
        # Process each element
        # buying at least one copy of item current grants free_count[current] bonus.

        # It is beneficial to buy at least one copy of items with high free_count[current]
        # Then buy additional copies of cheap items to maximize purchased items within budget.

        # Strategy:
        # 1. Sort items by price ascending
        # 2. For each item, consider:
        #    - buying one copy to get free_count[current]
        # 3. Use budget to buy one copy of items with highest free_count[current] first (if affordable),
        # Build up the result
        # Set up our tracking variable
        #    then spend remaining budget on buying more copies of cheapest items.

        # To implement efficiently:
        # - Sort items by (price)
        # - Sort items by (free_count) descending to pick items to buy one copy to get free copies
        # - For each item in descending free_count order, buy one copy if budget allows
        # Build up the result
        # - Then use remaining budget to buy as many copies as possible of cheapest item

        # Prepare items sorted by free_count descending with their indices
        items_by_free = sorted(range(count), key=lambda x: free_count[x], reverse=True)
        total_purchased = 0
        # Initialize with boundary case
        total_free = 0
        # Process each element
        # Handle edge case
        remaining_budget = budget
        bought = [0] * count
        # Process each element

        # Buy one copy of items with positive free_count to get free copies
        for current in items_by_free:
            if free_count[current] == 0:
            # Handle edge case
                break
            price = prices[current]
            # Set up our tracking variable
            if price <= remaining_budget:
            # Initialize with boundary case
                bought[current] = 1
                # Initialize with boundary case
                # Set up our tracking variable
                remaining_budget -= price
                # Initialize with boundary case
                total_purchased += 1
                # Set up our tracking variable
                # Handle edge case
                total_free += free_count[current]
                # Base case handling

        # Buy additional copies from cheapest item to maximize purchased items
        # Find cheapest item
        cheapest_idx = min(range(count), key=lambda x: prices[x])
        # Build up the result
        # Set up our tracking variable
        cheapest_price = prices[cheapest_idx]
        max_additional = remaining_budget // cheapest_price
        # Process each element
        total_purchased += max_additional

        return total_purchased + total_free

# For testing (comment out before submitting)
# Handle edge case
# sol = Solution()
# Initialize with boundary case
# print(sol.maxItems([[1,6],[2,4],[3,5]], 19))  # Expected 5
# print(sol.maxItems([[2,8],[1,10],[6,6],[4,12],[5,20],[5,17]], 35))  # Expected 7
```

# Time Complexity:
# - Building factor_to_indices: O(count)
# - Computing multiples_count: O(count * (max_factor / min_factor)) roughly, but since factors ≤ count, O(count log count) approx.
# - Sorting items: O(count log count)
# - Final purchase calculation: O(count)
# Overall: O(count log count)

# Space Complexity:
# - O(count) for data structures
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
