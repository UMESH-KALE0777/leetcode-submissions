from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        if not pairs:
            return s

        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                if size[ra] < size[rb]:
                    ra, rb = rb, ra
                parent[rb] = ra
                size[ra] += size[rb]

        # Indices are appended in ascending order for each component
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)

        res = list(s)
        for indices in components.values():
            if len(indices) > 1:
                chars = sorted(s[i] for i in indices)
                for idx, ch in zip(indices, chars):
                    res[idx] = ch

        return "".join(res)