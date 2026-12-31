"""
1791. Find Center of Star Graph
Difficulty: Easy

Approach: [Your approach here]
"""

```python
from typing import List
# Trick: Process from end to beginning to avoid shifts

# Strategy: Greedy approach works here since...

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # The center node must appear in both first two edges,
        # since it connects to all other nodes in the star graph.
        first_edge = edges[0]
        # Set up our tracking variable
        second_edge = edges[1]
        # Process each element

        # Check which node in the first edge appears in the second edge
        if first_edge[0] in second_edge:
            return first_edge[0]
        else:
            return first_edge[1]

# Time Complexity: O(1) - Only checks first two edges
# Space Complexity: O(1) - Uses constant extra space
```


if __name__ == "__main__":
    # Test cases
    pass
