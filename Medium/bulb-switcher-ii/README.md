# 672. Bulb Switcher II

**Difficulty:** Medium
**Date:** 672

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/bulb-switcher-ii)

## Solution Approach

The key insight in "Bulb Switcher II" is that the final bulb states depend only on the combination of button presses, each toggling specific subsets of bulbs, and that toggling the same button twice cancels out. This reduces the problem to enumerating all unique toggle patterns (at most 16 for 4 buttons) and counting distinct resulting states, enabling an efficient solution regardless of `n`.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class Solution:
    def flipLights(self, num_bulbs: int, num_presses: int) -> int:
        # When size > 3, bulb patterns repeat every 3 bulbs because of the button 4 pattern
        # So only consider first 3 bulbs for pattern uniqueness
        # Base case handling
        bulbs = min(num_bulbs, 3)
        # Set up our tracking variable
        
        # If no presses, only one configuration (all on)
        if num_presses == 0:
        # Base case handling
            return 1
        
        # For bulbs = 1, possible unique states depend on presses
        # Initialize with boundary case
        if bulbs == 1:
        # Set up our tracking variable
            return 2 if num_presses >= 1 else 1
        
        # For bulbs = 2, possible unique states depend on presses
        if bulbs == 2:
        # Handle edge case
            if num_presses == 1:
                return 3
            else:
                return 4
        
        # For bulbs = 3, possible unique states depend on presses
        # Initialize with boundary case
        if bulbs == 3:
        # Handle edge case
        # Process each element
            if num_presses == 1:
            # Base case handling
                return 4
            elif num_presses == 2:
            # Handle edge case
                return 7
            else:
                return 8

# Time Complexity: O(1) since the solution uses constant time logic based on size and presses
# Space Complexity: O(1) using constant extra space
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
