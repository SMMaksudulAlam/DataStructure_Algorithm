class Solution:
    def calculate(self, s: str) -> int:
        #B > D==M > A==S
        def next_num(ind):
            if(s[ind] == '('):
                return 0, ind + 1

            ind_ = ind
            while(ind<len(s) and s[ind] not in ['(', ')', '+', '-', '*', '/']):
                ind +=1

            num = int(s[ind_:ind])
            return num, ind
        
        def cal(ind):
            stack = []
            while(ind<len(s) and s[ind] != ')'):
                if(s[ind] == '('):
                    num, ind = cal(ind+1)
                    stack.append(num)
                elif(s[ind] == '+'):
                    if(s[ind+1] == '('):
                        num, ind = cal(ind+2)
                        stack.append(num)
                    else:
                        num, ind = next_num(ind+1)
                        stack.append(num)
                elif(s[ind] == '-'):
                    if(s[ind+1] == '('):
                        num, ind = cal(ind+2)
                        stack.append(-num)
                    else:
                        num, ind = next_num(ind+1)
                        stack.append(-num)
                elif(s[ind] == '*'):
                    if(s[ind+1] == '('):
                        num, ind = cal(ind+2)
                        stack[-1] *= num
                    else:
                        num, ind = next_num(ind+1)
                        stack[-1] *= num
                elif(s[ind] == '/'):
                    if(s[ind+1] == '('):
                        num, ind = cal(ind+2)
                        div = stack.pop()
                        if(div % num == 0):
                            stack.append(div // num)
                        else:
                            res = div // num
                            if(res < 0):
                                res+=1
                            stack.append(res)

                    else:
                        num, ind = next_num(ind+1)
                        div = stack.pop()
                        if(div % num == 0):
                            stack.append(div // num)
                        else:
                            res = div // num
                            if(res < 0):
                                res+=1
                            stack.append(res)
                else:
                    num, ind = next_num(ind)
                    stack.append(num)

            ans = 0
            print(stack)
            for e in stack:
                ans += e
            return ans, ind+1
        
        ans, ind = cal(0)
        return ans

        