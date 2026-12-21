class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        dic = {5: 0, 10: 0, 20: 0}

        def is_change_possible(amnt):
            while(amnt>=20 and dic[20]>0):
                amnt -= 20
                dic[20] -= 1
            
            while(amnt>=10 and dic[10]>0):
                amnt -= 10
                dic[10] -= 1
            
            while(amnt>=5 and dic[5]>0):
                amnt -= 5
                dic[5] -= 1
            
            if(amnt>0):
                return False
            return True
        
        for b in bills:
            dic[b] += 1
            b-=5
            
            if(is_change_possible(b) == False):
                return False
        return True
            
