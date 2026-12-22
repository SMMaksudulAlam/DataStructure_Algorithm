import heapq as hq
class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        """
        row = len(heightMap)
        col = len(heightMap[0])
        l2r = []
        r2l = []
        t2b = []
        b2t = []

        for r in range(row):
            rw = heightMap[r][:]
            l2r.append(rw)

            rw = heightMap[r][:]
            r2l.append(rw)

            rw = heightMap[r][:]
            t2b.append(rw)

            rw = heightMap[r][:]
            b2t.append(rw)
        
        for r in range(row):
            for c in range(1, col):
                l2r[r][c] = max(l2r[r][c-1], l2r[r][c])
            
            for c in range(col-2, -1, -1):
                r2l[r][c] = max(r2l[r][c], r2l[r][c+1])
        
        for c in range(col):
            for r in range(1, row):
                t2b[r][c] = max(t2b[r-1][c], t2b[r][c])
            
            for r in range(row-2, -1, -1):
                b2t[r][c] = max(b2t[r][c], b2t[r+1][c])
        
        ans = 0
        for r in range(row):
            for c in range(col):
                mini = min(l2r[r][c], r2l[r][c], t2b[r][c], b2t[r][c])
                ans += max(0, mini - heightMap[r][c])
        return ans
        """

        row = len(heightMap)
        col = len(heightMap[0])

        h = []
        visited = set()

        for r in range(row):
            h.append((heightMap[r][0], r, 0))
            h.append((heightMap[r][-1], r, col-1))
        
        for c in range(1, col-1):
            h.append((heightMap[0][c], 0, c))
            h.append((heightMap[row-1][c], row-1, c))
        
        dir = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        hq.heapify(h)
        ans = 0

        while(h):
            height, r, c = hq.heappop(h)
            if((r, c) in visited):
                continue
            visited.add((r, c))

            for dr, dc in dir:
                r_ = dr+r
                c_ = dc+c
                if(0<=r_<row and 0<=c_<col and (r_, c_) not in visited):
                    if(heightMap[r_][c_]<height):
                        ans += (height - heightMap[r_][c_])
                        heightMap[r_][c_] = height

                    hq.heappush(h, (heightMap[r_][c_], r_, c_))
        return ans