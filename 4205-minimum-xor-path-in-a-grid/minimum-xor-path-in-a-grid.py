import heapq as hq
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        """
        row = len(grid)
        col = len(grid[0])

        for c in range(1, col):
            grid[0][c] ^=  grid[0][c-1]
        
        for r in range(1, row):
            grid[r][0] ^=  grid[r-1][0]
        
        for r in range(1, row):
            for c in range(1, col):
                grid[r][c] = min(grid[r][c]^grid[r][c-1] , grid[r][c]^grid[r-1][c])

        print(grid)
        
        return grid[-1][-1]

        #TC --> O(row*col)
        """
        #this does not work, as i fixed the value of every cell by taking min inistantly, which can back-fire later

        row = len(grid)
        col = len(grid[0])
        dic = {}
        dic[(0, 0)] = set()
        dic[(0, 0)].add(grid[0][0])

        for c in range(1, col):
            dic[(0, c)] = set()
            for val in dic[(0, c-1)]:
                xor_val = grid[0][c] ^  val  
                dic[(0, c)].add(xor_val)
        
        for r in range(1, row):
            dic[(r, 0)] = set()
            for val in dic[(r-1, 0)]:
                xor_val = grid[r][0] ^ val 
                dic[(r, 0)].add(xor_val)
        
        for r in range(1, row):
            for c in range(1, col):
                dic[(r, c)] = set()

                for val in dic[(r, c-1)]:
                    xor_val = grid[r][c] ^  val  
                    dic[(r, c)].add(xor_val)
                
                for val in dic[(r-1, c)]:
                    xor_val = grid[r][c] ^  val  
                    dic[(r, c)].add(xor_val)
        
        return min(dic[(row-1, col-1)])

        #TC --> O(row*col*(row + col))