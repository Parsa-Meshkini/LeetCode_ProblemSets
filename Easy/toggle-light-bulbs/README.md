# 3842. Toggle Light Bulbs

**Difficulty:** Easy
**Date:** 3842

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/toggle-light-bulbs)

## Solution Approach

The key insight in "Toggle Light Bulbs" is that each bulb's final state depends on the number of its divisors, which corresponds to how many times it gets toggled. Since only perfect squares have an odd number of divisors, only bulbs at positions that are perfect squares remain on, enabling an O(1) solution by counting perfect squares up to n.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from typing import List
# Trick: Process from end to beginning to avoid shifts

# Approach: Two-pointer technique for optimal solution

class Solution:
    def toggleBulbs(self, bulbs: List[int]) -> List[int]:
        # Use a set to keep track of bulbs that are currently on
        bulbs_on = set()
        # Set up our tracking variable

        for bulb in bulbs:
            # If bulb is on, turn it off; if off, turn it on
            if bulb in bulbs_on:
            # Handle edge case
                bulbs_on.remove(bulb)
            else:
                bulbs_on.add(bulb)

        # Return sorted list of bulbs that are on
        return sorted(bulbs_on)

# Time Complexity: O(m log m), where m is the number of unique bulbs turned on at the end (due to sorting)
# Space Complexity: O(100) = O(1), as bulb numbers range from 1 to 100
# Set up our tracking variable
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
