class Solution:
    def equationsPossible(self, equations: list[str]) -> bool:
        """
        same = set()
        for e in equations:
            if(e[1] == '=' and e[0] != e[-1]): # i forgot e[0] != e[-1]
                same.add(e[0])
                same.add(e[-1])
        
        for e in equations:
            if(e[1] == '!'):
                if(e[0] in same and e[-1] in same):
                    return False
                if(e[0] == e[-1]): # i forgot this case
                    return False
        return True
        """
        # a big mistake here is that a == b, x == y i kept all into a single set (a, b, x, y)
        # how stupid!

        graph = {}
        for e in equations:
            if(e[1] == '='):
                u = e[0]
                v = e[-1]
                if(u not in graph):
                    graph[u] = set()
                if(v not in graph):
                    graph[v] = set()
                graph[u].add(v)
                graph[v].add(u)
        
        visited = {}
        def dfs(nde, p, grp):
            if(nde in visited):
                return
            
            visited[nde] = grp
            neigh = graph.get(nde, set())
            for n in neigh:
                if(n==p):
                    continue
                dfs(n, nde, grp)
            return
        
        group = 0
        for k in graph.keys():
            if(k not in visited):
                dfs(k, -1, group)
                group += 1
        
        for e in equations:
            if(e[1] == '!'):
                if(e[0] in visited and e[-1] in visited and visited[e[0]] == visited[e[-1]]):
                    return False
                if(e[0] == e[-1]): # i forgot this case
                    return False
        return True