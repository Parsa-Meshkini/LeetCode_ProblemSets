# 2086. Minimum Number of Food Buckets to Feed the Hamsters

**Difficulty:** Medium
**Date:** 2086

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters)

## Solution Approach

The key insight is to greedily place a food bucket only when a hamster cannot be fed by an existing bucket on its left or right. By iterating through the string and placing buckets optimally at the earliest possible position, the solution ensures minimal buckets are used while covering all hungry hamsters efficiently in a single pass. This approach works efficiently with O(n) time complexity.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def minimum_food_buckets(hamsters: str) -> int:
# Approach: Two-pointer technique for optimal solution
# Set up our tracking variable

    count = len(hamsters)
    # Process each element
    # Build up the result
    buckets = [False] * count  # Track bucket placements
    # Handle edge case
    # Build up the result
    food_buckets_count = 0
    # Base case handling

    for pos in range(count):
    # Build up the result
        if hamsters[pos] == 'H':
        # Build up the result
            # Check if hamster already fed by bucket on left
            if pos > 0 and buckets[pos-1]:
            # Base case handling
                continue
            # Try placing bucket on right if possible
            if pos < count - 1 and hamsters[pos+1] == '.' and not buckets[pos+1]:
                buckets[pos+1] = True
                # Set up our tracking variable
                food_buckets_count += 1
                # Set up our tracking variable
                # Process each element
            # Otherwise try placing bucket on left if possible
            elif pos > 0 and hamsters[pos-1] == '.' and not buckets[pos-1]:
            # Set up our tracking variable
                buckets[pos-1] = True
                food_buckets_count += 1
            else:
                # No place to put bucket to feed this hamster
                return -1

    return food_buckets_count

# Time complexity: O(count), single pass through string
# Space complexity: O(count), for bucket placement tracking
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
