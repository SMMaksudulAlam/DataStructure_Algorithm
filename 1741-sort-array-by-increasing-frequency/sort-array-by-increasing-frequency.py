class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        dic = {}
        for e in nums:
            dic[e] = dic.get(e, 0) + 1
        lst = []
        for k, v in dic.items():
            lst.append([v, k])

        lst.sort(key = lambda x: [x[0], -x[1]])
        ans = []
        for f, val in lst:
            ans += [val]*f
        return ans