class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        graph = {}
        for u, v in pairs:
            if(u not in graph):
                graph[u] = set()
            if(v not in graph):
                graph[v] = set()
            graph[u].add(v)
            graph[v].add(u)
        

        track = [-1]*len(s)

        def dfs(nde, p, grp):
            if(track[nde] != -1):
                return 
            
            track[nde] = grp
            neigh = graph.get(nde, set())
            for n in neigh:
                if(n==p):
                    continue
                dfs(n, nde, grp)
            return
        
        grp_count = 0
        for k in graph.keys():
            if(track[k] == -1):
                dfs(k, -1, grp_count)
                grp_count += 1
        
        char_groups = [[] for _ in range(grp_count)]
        for i in range(len(track)):
            if(track[i]!=-1):
                char_groups[track[i]].append(s[i])
        
        for grp in char_groups:
            grp.sort()
        
        for i in range(len(track)-1, -1, -1):
            if(track[i]==-1):
                track[i] = s[i]
            else:
                track[i] = char_groups[track[i]].pop()
        
        s = "".join(track)
        return s