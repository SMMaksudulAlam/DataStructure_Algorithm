class Solution:
    def isSolvable(self, words: list[str], result: str) -> bool:
        for w in words:
            if(len(w)>len(result)):
                return False
                
        first_letters = set()
        for i, w in enumerate(words):
            if(len(w)>1):
                first_letters.add(w[0])
            words[i] = w[::-1]

        if(len(result) > 1):
            first_letters.add(result[0])
        
        result = result[::-1]

        occupied = set()
        dic = {}

        def assign(col, row, carry):
            if(row == len(words)):
                ch = result[col]
                if(ch in dic):
                    if(dic[ch] != carry%10):
                        return False
                    return solve(col+1, carry//10)
                else:
                    d = carry % 10
                    new_carry = carry // 10
                    if(d in occupied):
                        return False
                    if(d == 0 and ch in first_letters):
                        return False
                    dic[ch] = d
                    occupied.add(d)
                    if(solve(col+1, new_carry)):
                        return True
                    del dic[ch]
                    occupied.remove(d)
                    return False
            
            sm = carry
            if(col>=len(words[row])):
                return assign(col, row+1, sm)

            ch = words[row][col]
            if(ch in dic):
                return assign(col, row+1, sm+dic[ch])
            
            for val in range(10):
                if(val in occupied):
                    continue
                if(val == 0 and ch in first_letters):
                    continue
                
                dic[ch] = val
                occupied.add(val)

                if(assign(col, row+1, sm+val)):
                    return True

                del dic[ch]
                occupied.remove(val)
            return False

        def solve(col, carry):
            if(col == len(result)):
                if(carry == 0):
                    return True
                return False
            return assign(col, 0, carry)

        res = solve(0, 0)
        return res