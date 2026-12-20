class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        """
        points.sort(key = lambda x:x[0])

        slopes = {}
        slopes_visited = {}

        def find_slope(i, j):
            xi, yi = points[i]
            xj, yj = points[j]
            return (yi-yj) / (xi-xj) if xi!=xj else math.inf

        for i in range(len(points)):
            for j in range(i+1, len(points)):
                s = find_slope(i, j)
                if(s not in slopes):
                    slopes[s] = {}
                
                if((s,i) in slopes_visited and (s,j) in slopes_visited and slopes_visited[(s,i)] == slopes_visited[(s,j)]):
                    continue

                if(i not in slopes[s]):
                    slopes[s][i] = set()
                slopes[s][i].add(i)
                slopes[s][i].add(j)

                slopes_visited[(s,i)] = i
                slopes_visited[(s,j)] = i
        
        ans = 0
        for k, v in slopes.items():
            counts = []
            for k_, v_ in v.items():
                ln = len(v_)
                cnt = (ln*(ln-1))//2
                counts.append(cnt)
            if(len(counts)>=2):
                ans_ = 1
                for a in counts:
                    ans_*=a
                ans += ans_
        return ans
        """
        #this has couple of issues


        points.sort(key = lambda x:x[0])

        segs_on_lines = {}
        mids = {}

        for i in range(len(points)):
            for j in range(i+1, len(points)):
                
                xi, yi = points[i]
                xj, yj = points[j]
                dy = yi-yj
                dx = xi-xj

                gcd_xy = gcd(dx, dy)
                dy //= gcd_xy
                dx //= gcd_xy

                if(dx<0 or (dx==0 and dy<0)):
                    dx = -dx
                    dy = -dy

                c = dx*yi - dy*xi
                if((dx, dy) not in segs_on_lines):
                    segs_on_lines[(dx, dy)] = {}
                
                if(c not in segs_on_lines[(dx, dy)]):
                    segs_on_lines[(dx, dy)][c] = 0
                
                segs_on_lines[(dx, dy)][c] += 1 

                m = (xi+xj, yi+yj)
                if(m not in mids):
                    mids[m] = {}
                mids[m][(dx, dy)] = mids[m].get((dx, dy), 0) + 1
                
        ans = 0
        
        for k, v in segs_on_lines.items():
            cnts = 0
            for k_, v_ in v.items():
                ans += cnts * v_
                cnts += v_

        for k, v in mids.items():
            cnts = 0
            for k_, v_ in v.items():
                ans -= cnts * v_
                cnts += v_
            
        return ans