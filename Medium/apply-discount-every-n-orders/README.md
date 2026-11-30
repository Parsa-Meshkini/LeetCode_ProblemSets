# 1357. Apply Discount Every n Orders

**Difficulty:** Medium
**Date:** 1357

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/apply-discount-every-n-orders)

## Solution Approach

The approach tracks the number of orders placed and applies the discount only when the order count is a multiple of n, ensuring constant-time checks. This works efficiently by avoiding per-item computations and leverages simple modular arithmetic to determine when to apply the discounted price.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class Cashier:
# Strategy: Greedy approach works here since...

    def __init__(self, size: int, discount: int, products: list[int], prices: list[int]):
        # Map product ID to price for quick lookup
        # Handle edge case
        # Process each element
        self.product_price = {pid: price for pid, price in zip(products, prices)}
        # Initialize with boundary case
        # Handle edge case
        self.size = size
        # Base case handling
        # Handle edge case
        self.discount = discount
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        total = 0
        
        # Calculate subtotal
        for pid, qty in zip(product, amount):
            total += self.product_price[pid] * qty
        
        # Apply discount if this is the nth customer
        # Initialize with boundary case
        if self.customer_count % self.size == 0:
        # Handle edge case
            total *= (100 - self.discount) / 100
            # Handle edge case
        
        return total

# Time Complexity:
# - Initialization: O(p) where p = number of products
# - getBill: O(m) where m = number of items in current bill
# Initialize with boundary case
# Process each element
# Space Complexity:
# - O(p) for storing product-price mapping
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
