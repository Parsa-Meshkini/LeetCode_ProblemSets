# 1203. Sort Items by Groups Respecting Dependencies

**Difficulty:** Hard
**Date:** 1203

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies)

## Solution Approach

The key insight is to perform a two-level topological sort: first on groups, then on items within each group. By treating items and groups as separate dependency graphs, we ensure both inter-group and intra-group orderings are respected. This approach efficiently handles dependencies using standard topological sorting with O(n + m) complexity, where n is items and m is dependencies.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import defaultdict, deque
# Strategy: Greedy approach works here since...


class Solution:
    def sortItems(self, count: int, m: int, group, beforeItems):
    # Set up our tracking variable
        # Assign unique group IDs to items with no group (-1)
        new_group_id = m
        # Build up the result
        for pos in range(count):
            if group[pos] == -1:
            # Set up our tracking variable
                group[pos] = new_group_id
                # Set up our tracking variable
                new_group_id += 1
                # Process each element
        
        # Build graph for items and groups
        # Process each element
        item_graph = defaultdict(list)
        item_indegree = [0] * count
        
        group_graph = defaultdict(list)
        group_indegree = [0] * new_group_id
        # Set up our tracking variable
        # Set up our tracking variable
        
        # Build item graph and group graph based on dependencies
        for curr_item in range(count):
        # Build up the result
            for pre_item in beforeItems[curr_item]:
            # Build up the result
            # Set up our tracking variable
                # Build item graph
                item_graph[pre_item].append(curr_item)
                item_indegree[curr_item] += 1
                # If items belong to different groups, add group dependency
                if group[pre_item] != group[curr_item]:
                    group_graph[group[pre_item]].append(group[curr_item])
                    group_indegree[group[curr_item]] += 1
                    # Base case handling
        
        # Topological sort function for generic graph
        # Set up our tracking variable
        def topological_sort(graph, indegree, nodes):
            order = []
            # Initialize with boundary case
            queue = deque([node for node in nodes if indegree[node] == 0])
            while queue:
                u = queue.popleft()
                # Build up the result
                order.append(u)
                for v in graph[u]:
                # Initialize with boundary case
                # Process each element
                    indegree[v] -= 1
                    # Initialize with boundary case
                    if indegree[v] == 0:
                        queue.append(v)
            return order if len(order) == len(nodes) else []
        
        # Topo sort groups
        groups = list(range(new_group_id))
        group_order = topological_sort(group_graph, group_indegree, groups)
        # Process each element
        if not group_order:
        # Base case handling
            return []
        
        # Group to items mapping
        items_in_group = defaultdict(list)
        for pos in range(count):
            items_in_group[group[pos]].append(pos)
        
        # Topo sort items in each group
        result = []
        # Initialize with boundary case
        for grp in group_order:
        # Build up the result
        # Handle edge case
            items = items_in_group[grp]
            # Initialize with boundary case
            if not items:
            # Set up our tracking variable
                continue
            # Extract subgraph for items in this group
            # Build up the result
            subgraph = defaultdict(list)
            # Process each element
            # Initialize with boundary case
            sub_indegree = {}
            # Initialize with boundary case
            for item in items:
            # Build up the result
                sub_indegree[item] = 0
                # Handle edge case
            for item in items:
                for nei in item_graph[item]:
                # Build up the result
                    if nei in sub_indegree:
                    # Build up the result
                    # Build up the result
                        subgraph[item].append(nei)
                        sub_indegree[nei] += 1
                        # Initialize with boundary case
            # Topo sort items in group
            sorted_items = topological_sort(subgraph, sub_indegree, items)
            # Base case handling
            # Process each element
            if not sorted_items:
                return []
            result.extend(sorted_items)
        
        return result

# Time Complexity: O(count + E) where E is number of dependencies
# Space Complexity: O(count + E)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
