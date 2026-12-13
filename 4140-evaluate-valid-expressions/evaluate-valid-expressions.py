class Solution:
    def evaluateExpression(self, expression: str) -> int:
        commas = {}
        stck = []

        op = -1
        for i, e in enumerate(expression):
            if(e == '('):
                stck.append([i])
            if(e == ','):
                stck[-1].append(i)
            if(e == ')'):
                s, ind = stck.pop()
                commas[(s, i)] = ind
        
        def evaluate(s, e):
            if(expression[s] in ['a', 's', 'm', 'd']):
                operator = expression[s:s+3]
                ind = commas[(s+3, e)]

                operand1 = evaluate(s+4, ind-1)
                operand2 = evaluate(ind+1, e-1)

                if(operator == "add"):
                    return operand1 + operand2
                if(operator == "sub"):
                    return operand1 - operand2
                if(operator == "mul"):
                    return operand1 * operand2
                if(operator == "div"):
                    return operand1 // operand2
            return int(expression[s:e+1])
        
        ans = evaluate(0, len(expression)-1)
        return ans