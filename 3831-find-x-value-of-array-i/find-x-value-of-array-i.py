class Solution:
    def resultArray(self, nums: List[int], k: int) -> List[int]:
        count = [[0]*k for _ in range(len(nums))]

        rem = nums[0]%k
        count[0][rem] = 1
        for i in range(1, len(nums)):
            rem = nums[i]%k
            count[i][rem] = 1

            for r in range(k):
                ind = (r*rem)%k
                count[i][ind] += count[i-1][r]
        ans = [0]*k
        for i in range(len(nums)):
             for r in range(k):
                ans[r] += count[i][r]
        return ans
