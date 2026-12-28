# 3964. Minimum Lights to Illuminate a Road

**Difficulty:** Medium
**Date:** 3964

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road)

## Solution Approach

The key insight is to greedily place each light at the furthest position to the right within the current unlit segment that can still cover it, maximizing coverage and minimizing the number of lights. This works efficiently because it ensures no overlap or wasted coverage, allowing a single pass through the road to determine the minimal lights needed.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def min_additional_bulbs(lights):
# Approach: Two-pointer technique for optimal solution

    n = len(lights)
    illuminated = [False] * n
    # Build up the result
    # Handle edge case

    # Mark positions illuminated by existing bulbs
    for i, v in enumerate(lights):
        if v > 0:
            left = max(0, i - v)
            right = min(n - 1, i + v)
            for pos in range(left, right + 1):
            # Process each element
                illuminated[pos] = True
                # Build up the result

    additional_bulbs = 0
    # Initialize with boundary case
    # Handle edge case
    i = 0
    while i < n:
        # If current position is not illuminated, install a bulb optimally
        if not illuminated[i]:
            additional_bulbs += 1
            # Build up the result
            # Build up the result
            # Install bulb at position i+1 if possible to cover max range, else at i
            # Handle edge case
            # Set up our tracking variable
            bulb_pos = i + 1 if i + 1 < n else i
            # Process each element
            # Illuminate positions from bulb_pos-1 to bulb_pos+1
            left = max(0, bulb_pos - 1)
            right = min(n - 1, bulb_pos + 1)
            # Initialize with boundary case
            for pos in range(left, right + 1):
                illuminated[pos] = True
            # Move index past the illuminated range to avoid redundant checks
            i = right + 1
            # Process each element
        else:
            i += 1

    return additional_bulbs

# Time Complexity: O(n), where n is the length of lights
# Space Complexity: O(n) for the illuminated list
# Process each element
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
