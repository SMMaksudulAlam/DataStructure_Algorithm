class Solution:
    def totalNQueens(self, n: int) -> int:
        col = set()
        d = set()
        inv_d = set()

        est = set()

        ans = 0
        def build(r, s):
            nonlocal ans
            if(r == n):
                if(s not in est):
                    est.add(s)
                    ans += 1
                return
            
            for c in range(n):
                if(c not in col and (r-c not in d) and (r+c not in inv_d)):
                    col.add(c)
                    d.add(r-c)
                    inv_d.add(r+c)
                    if(not s):
                        build(r+1, f"{r}_{c}")
                    else:
                        build(r+1, f"{s}__{r}_{c}")
                    col.remove(c)
                    d.remove(r-c)
                    inv_d.remove(r+c)

        build(0, "")
        return ans

        #TC --> O(n^n)