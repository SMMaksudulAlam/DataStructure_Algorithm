class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        q = arr[:]
        q.sort()
        if(q == arr):  #i did not perform this
            return []
        q = deque(q)

        def next_elem():
            if(not q):
                return -1
            
            n = q.popleft()
            for i, e in enumerate(arr):
                if(e == n):
                    return i
            return -1

        def rev(ind):
            left = 0
            right = ind
            while(left <= right):
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
            return

        
        ans = []

        while(True):
            ind = next_elem()
            if(ind == -1):
                break

            if(ind == 0): #i missed this part
                continue

            ans.append(ind)
            rev(ind-1)
            ans.append(ind+1)
            rev(ind)
        
        ans.append(len(arr))
        rev(len(arr)-1)
        return ans


"""
4, 2, 3, 1
1, 3, 2, 4

3, 1, 2, 4
2, 1, 3, 4

1, 2, 3, 4
3, 2, 1, 4

1, 2, 3, 4
4, 3, 2, 1
"""