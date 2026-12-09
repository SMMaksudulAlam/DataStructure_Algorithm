class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice_win = False
        rmve = 10

        while(n>=rmve):
            n -= rmve 
            rmve -= 1              #i forget this
            if(not alice_win):
                alice_win = True
            else:
                alice_win = False

        return alice_win