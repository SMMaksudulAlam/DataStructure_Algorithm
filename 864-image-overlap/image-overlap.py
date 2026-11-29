class Solution:
    def largestOverlap(self, img1: list[list[int]], img2: list[list[int]]) -> int:
        row = len(img1)
        col = len(img1[0])

        ans = 0

        #keep img2 always static
        def scan_topleft_bottomright(img1, img2):  #img2 is base; img1 moves over it. (img1, img2) and (img2, img1) parameter order indicated two different direct of scanning
            nonlocal ans
            for i2 in range(row):
                for j2 in range(col):
                    count = 0
                    for i1 in range(i2, row):
                        for j1 in range(j2, col):
                            if(img1[i1-i2][j1-j2] == 1 and  img2[i1][j1] == 1):
                                count += 1
                    ans = max(ans, count)
            return
        
        def scan_topright_to_bottomleft(img1, img2): 
            nonlocal ans
            for i2 in range(row):
                for j2 in range(col-1, -1, -1):
                    count = 0
                    for i1 in range(i2, row):
                        for j1 in range(j2, -1, -1):
                            if(img1[i1-i2][col-1-(j2-j1)] == 1 and  img2[i1][j1] == 1):
                                count += 1
                    ans = max(ans, count)
            return

        scan_topleft_bottomright(img1, img2)
        scan_topleft_bottomright(img2, img1)
        scan_topright_to_bottomleft(img1, img2)
        scan_topright_to_bottomleft(img2, img1)
        return ans