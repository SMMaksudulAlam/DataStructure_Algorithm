class Solution:
    def evaluate(self, expression: str) -> int:
        def splitter(s):
            ar = []
            op = 0
            start = 0
            for i in range(len(s)):
                if(s[i] == " " and op == 0):
                    ar.append(s[start:i])
                    start = i + 1
                if(s[i] == "("):
                    op += 1
                if(s[i] == ")"):
                    op -=1
            ar.append(s[start:])
            return ar
        
        def evalulate(exp, scope):
            if(exp[0].isdigit() or exp[0] == "-"):
                return int(exp)
            if(exp[0] == "("):
                new_exp = splitter(exp[1:-1])
                return evalulate(new_exp, scope)
            if(exp[0] in ["let", "mult", "add"]):
                if(exp[0] == "add"):
                    return evalulate(exp[1], scope) + evalulate(exp[2], scope)
                elif(exp[0] == "mult"):
                    return evalulate(exp[1], scope) * evalulate(exp[2], scope)  
                else:
                    new_scope = scope.copy()
                    ind = 1
                    while(ind<len(exp)-1):
                        new_scope[exp[ind]] = evalulate(exp[ind+1], new_scope)
                        ind += 2
                    return evalulate(exp[-1], new_scope)
            else:
                return scope[exp]
            
        ans = evalulate(expression, {})
        return ans
