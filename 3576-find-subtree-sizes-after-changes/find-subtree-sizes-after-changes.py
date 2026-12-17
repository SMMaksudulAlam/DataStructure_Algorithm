class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        ans = [0]*len(parent)

        graph = {}
        for i, e in enumerate(parent):
            if(e not in graph):
                graph[e] = set()
            graph[e].add(i)
        
        def dfs(nde, dic):
            child_count = 1
            ch = s[nde]
            if(ch not in dic):
                dic[ch] = [nde] # i did not maintain stack last time, kept the index of farthest ancestor, as a result the decedent always went to the farthest ancesstor
            else:
                dic[ch].append(nde)
            
            neigh = graph.get(nde, set())
            for n in neigh:
                child_count += dfs(n, dic)
            
            ans[nde] += child_count #i missed +=, only put =

            dic[ch].pop()
            if(len(dic[ch]) == 0):
                del dic[ch]

            if(ch in dic):
                ans[dic[ch][-1]] += ans[nde] #i added child_count instead of  ans[nde]
                return 0
            return ans[nde] #i returned child_count
        
        cnt = dfs(0, {})
        ans[0] = cnt
        return ans