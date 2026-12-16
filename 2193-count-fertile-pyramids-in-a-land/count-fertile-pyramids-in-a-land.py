class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        top_to_bottom = [[0]*col for _ in range(row)]
        bottom_to_top = [[0]*col for _ in range(row)]

        for r in range(row):
            for c in range(col):
                if(grid[r][c] == 1):
                    top_to_bottom[r][c] = 1
                    if(r>0):
                        top_to_bottom[r][c] += top_to_bottom[r-1][c]
        
        count = 0
        for r in range(row):
            for c in range(col):
                if(top_to_bottom[r][c] > 1):
                    prev_mini = top_to_bottom[r][c]
                    itr = 1
                    broken = False
                    while(c-itr>=0 and c+itr<col):
                        cur_mini = min(top_to_bottom[r][c-itr], top_to_bottom[r][c+itr])
                        if(cur_mini == 0):
                            break
                        if(cur_mini >= prev_mini - 1):
                            prev_mini -= 1
                        else:
                            prev_mini = cur_mini
                        if(prev_mini == 1):
                            broken = True
                            count += itr
                            break
                        itr+=1
                    if(not broken):
                        if(itr > 1):
                            count += (itr-1)

        for r in range(row-1, -1, -1):
            for c in range(col):
                if(grid[r][c] == 1):
                    bottom_to_top[r][c] = 1
                    if(r<row-1):
                        bottom_to_top[r][c] += bottom_to_top[r+1][c]

        for r in range(row-1, -1, -1):
            for c in range(col):
                if(bottom_to_top[r][c] > 1):
                    prev_mini = bottom_to_top[r][c]
                    itr = 1
                    broken = False
                    while(c-itr>=0 and c+itr<col):
                        cur_mini = min(bottom_to_top[r][c-itr], bottom_to_top[r][c+itr])
                        if(cur_mini == 0):
                            break
                        if(cur_mini >= prev_mini - 1):
                            prev_mini -= 1
                        else:
                            prev_mini = cur_mini
                        if(prev_mini == 1):
                            count +=  itr
                            broken = True
                            break
                        itr+=1
                    if(not broken):
                        if(itr>1):
                            count += (itr-1)

        return count
            
