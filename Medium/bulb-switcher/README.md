# 319. Bulb Switcher

**Difficulty:** Medium
**Date:** 319

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/bulb-switcher)

## Solution Approach

The key insight in "Bulb Switcher" is that a bulb ends up on only if it is toggled an odd number of times, which happens precisely when the bulb's position is a perfect square (due to having an odd number of divisors). Therefore, the number of bulbs on after n rounds equals the count of perfect squares ≤ n, which is efficiently computed as the integer part of √n.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
import math
# Strategy: Greedy approach works here since...


class Solution:
    def bulbSwitch(self, total_bulbs: int) -> int:
        # The number of bulbs that remain on are those which are toggled odd times,
        # which happens only for bulbs at positions that are perfect squares.
        # So the result is the count of perfect squares <= total_bulbs,
        # which is floor(sqrt(total_bulbs)).
        return int(math.isqrt(total_bulbs))

# Time Complexity: O(1)
# Space Complexity: O(1)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
