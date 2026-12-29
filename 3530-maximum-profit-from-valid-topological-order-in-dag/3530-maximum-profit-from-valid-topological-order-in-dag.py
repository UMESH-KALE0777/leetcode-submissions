from collections import defaultdict
from typing import List

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        pre = [0] * n

        for u, v in edges:
            adj[u].append(v)
            indeg[v] += 1
            pre[v] |= 1 << u

        # Kahn's topological sort to compute transitive closure
        topo = [u for u in range(n) if indeg[u] == 0]
        for u in topo:
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    topo.append(v)

        anc = [0] * n
        for u in topo:
            u_reach = anc[u] | (1 << u)
            for v in adj[u]:
                anc[v] |= u_reach

        desc = [0] * n
        for u in reversed(topo):
            d = 0
            for v in adj[u]:
                d |= desc[v] | (1 << v)
            desc[u] = d

        # Chain twin nodes (identical ancestors & descendants) by ascending score
        groups = defaultdict(list)
        for u in range(n):
            groups[(anc[u], desc[u])].append(u)

        for group in groups.values():
            if len(group) > 1:
                group.sort(key=score.__getitem__)
                for i in range(len(group) - 1):
                    pre[group[i + 1]] |= 1 << group[i]

        nodes = [(1 << v, pre[v] | (1 << v), pre[v], score[v]) for v in range(n)]

        # Rolling layer-by-layer DP over reachable order ideals
        curr = {0: 0}
        for pos in range(1, n + 1):
            nxt = {}
            nxt_get = nxt.get
            layer_nodes = [(bit, check, req, s * pos) for bit, check, req, s in nodes]

            for mask, val in curr.items():
                for bit, check, req, gain in layer_nodes:
                    if mask & check == req:
                        nmask = mask | bit
                        nval = val + gain
                        if nval > nxt_get(nmask, 0):
                            nxt[nmask] = nval
            curr = nxt

        return curr[(1 << n) - 1]