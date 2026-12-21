class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n+1))
        self.size = [1] * (n + 1)
        self.components = n

    def union(self, u: int, v: int) -> bool:
        root_u, root_v = self.find(u), self.find(v)
        if root_u == root_v:
            return False
        
        if self.size[root_u] < self.size[root_v]:
            root_u, root_v = root_v, root_u
        self.parent[root_v] = root_u
        self.size[root_u] += self.size[root_v]
        self.components -= 1
        return True
    
    def find(self, u: int) -> int:
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: list[list[int]]) -> int:
        alice, bob = UnionFind(n), UnionFind(n)
        edges_kept = 0

        for t, u, v in edges:
            if t == 3:
                if alice.union(u, v) | bob.union(u, v):
                    edges_kept += 1
        
        if alice.components == 1 and bob.components == 1:
            return len(edges) - edges_kept
        
        for t, u, v in edges:
            if t == 1 and alice.union(u,v):
                edges_kept += 1
            if t == 2 and bob.union(u,v):
                edges_kept += 1
            
        if alice.components == 1 and bob.components == 1:
            return len(edges) - edges_kept
        
        return -1