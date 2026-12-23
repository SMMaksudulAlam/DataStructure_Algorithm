class Solution:
    def minInsertions(self, s: str) -> int:
        q = deque()
        count = 0
        for e in s:
            if(e == ")"):
                if(q and q[-1] == ")"):
                    q[-1]+=")"
                else:
                    q.append(e)
            else:
                if(q and q[-1] == ")"):
                    q[-1]+=")"
                    count += 1
                q.append(e)
        
        if(q and q[-1] == ")"):
            q[-1]+=")"
            count += 1
        
        stack = []
        while(q):
            e = q.popleft()
            if(e == "("):
                stack.append(e)
            else:
                if(stack):
                    stack.pop()
                else:
                    count += 1
        
        count += len(stack)*2
        return count