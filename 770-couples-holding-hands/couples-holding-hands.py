class Solution:
    def minSwapsCouples(self, row: list[int]) -> int:
        ans = 0
        for i in range(0, len(row), 2):
            n1 = row[i]
            n2 = row[i+1]

            if(n1 % 2 == 0):
                n1_p = n1+1
                if(n2 == n1_p):
                    continue

                j = i+2
                while(j<len(row) and row[j] != n1_p):
                    j+=1
                
                row[i+1], row[j] = row[j], row[i+1]
                ans += 1

            else:
                n1_p = n1-1
                if(n2 == n1_p):
                    continue
                
                j = i+2
                while(j<len(row) and row[j] != n1_p):
                    j+=1
                
                row[i+1], row[j] = row[j], row[i+1]
                ans += 1

        return ans