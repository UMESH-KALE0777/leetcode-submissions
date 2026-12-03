
from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs for item-level and group-level dependencies
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                # Add item dependency
                item_graph[prev].append(i)
                item_indegree[i] += 1

                # Add group dependency if groups are different
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo_sort(graph, indegree):
            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == len(indegree):
                return result

            return []

        # Sort groups
        sorted_groups = topo_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        # Sort items
        sorted_items = topo_sort(item_graph, item_indegree)

        if not sorted_items:
            return []

        # Group items according to topological group order
        group_items = [[] for _ in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Build final answer
        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
