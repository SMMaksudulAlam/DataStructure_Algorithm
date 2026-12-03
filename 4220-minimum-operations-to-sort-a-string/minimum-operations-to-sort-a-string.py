class Solution:
    def minOperations(self, s: str) -> int:
        srted = True

        for i in range(1, len(s)):
            if(ord(s[i]) < ord(s[i-1])):
                srted = False
                break

        if(srted):
            return 0

        if(len(s) == 2):
            return -1
        
        f_elem = ord('z')
        l_elem = ord('a')

        dic = {}
        for i, e in enumerate(s):
            if(e not in dic):
                dic[e] = []
            if(ord(e)>l_elem):
                l_elem = ord(e)
            if(ord(e)<f_elem):
                f_elem = ord(e)
            dic[e].append(i)
        
        
        l_lst = dic[chr(l_elem)]
        f_lst = dic[chr(f_elem)]

        if(f_lst[0] == 0 or l_lst[-1] == len(s)-1):
            return 1
        
        if(l_lst[0] == 0 and f_lst[-1] == len(s)-1):
            if(len(l_lst)>1 or len(f_lst)>1):
                return 2
            return 3
        return 2