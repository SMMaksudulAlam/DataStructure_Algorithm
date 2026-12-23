class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        dic = {}
        for i, e in enumerate(nums):
            dic[e] = i
        
        for prev, nxt in operations:
            ind = dic[prev]
            del dic[prev]
            dic[nxt] = ind

        for k, v in dic.items():
            nums[v] = k
        return nums