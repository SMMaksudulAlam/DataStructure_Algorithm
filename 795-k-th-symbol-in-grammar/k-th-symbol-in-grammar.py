class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        #0
        #01
        #0110
        #01101001
        #0110100110010110
        #01101001100101101001011001101001

        def kth(n, k):
            if(n == 1):
                if(k == 1):
                    return 0 
                else:
                    return 1

            if(k>2**(n-1)):
                k -= 2**(n-1)
                return 1-kth(n-1, k)

            return kth(n-1, k)

        n -= 1
        if(n == 0):
            return 0

        return kth(n, k)