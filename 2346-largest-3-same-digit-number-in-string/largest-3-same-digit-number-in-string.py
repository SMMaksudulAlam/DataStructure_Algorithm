class Solution:
    def largestGoodInteger(self, num: str) -> str:
        ans = ""
        left = 0
        for right in range(1, len(num)):
            if(num[right] != num[left]):
                left = right
                continue
            if(right-left+1>=3):
                if(not ans or int(ans[0]) < int(num[right])):
                    ans = num[right-2:right+1]
        return ans