class Solution:
    def findColoredRoot(self, edges: list[list[int]], colors: str) -> int:
        n = len(edges) + 1
        in_deg = [0]*n
        out_deg = [0]*n

        def order(nde1, nde2):
            clr1 = colors[nde1]
            clr2 = colors[nde2]

            if(clr1 == "R" and clr2 == "B"):
                return True, nde1, nde2
            if(clr1 == "B" and clr2 == "W"):
                return True, nde1, nde2
            if(clr1 == "W" and clr2 == "R"):
                return True, nde1, nde2

            if(clr2 == "R" and clr1 == "B"):
                return True, nde2, nde1
            if(clr2 == "B" and clr1 == "W"):
                return True, nde2, nde1
            if(clr2 == "W" and clr1 == "R"):
                return True, nde2, nde1
            
            return False, None, None
        
        graph = {i: set() for i in range(n)}
        for u, v in edges:
            can_order, u, v = order(u, v)
            if(not can_order):
                return -1
            graph[u].add(v)

            out_deg[u] += 1
            in_deg[v] += 1

            if(out_deg[u]>2 or in_deg[v]>1):
                return -1

        ndes = []
        for i in range(n):
            if(in_deg[i] == 0):
                ndes.append(i)
        if(len(ndes)>1):
            return -1
        
        parent = ndes[0]
        visited = set()
        visited.add(parent)

        while(ndes):
            ndes_ = []
            while(ndes):
                nde = ndes.pop()
                neigh = graph[nde]
                for nei in neigh:
                    if(nei in visited):
                        return -1
                    ndes_.append(nei)
                    visited.add(nei)
            if(ndes_):
                ndes = ndes_
        if(len(visited) == n):
            return parent
        return -1