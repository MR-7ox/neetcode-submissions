class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        ans = 0
        for op in operations:
            if op == '+':
                res = stack[-1] +stack[-2]

            elif op == 'C':
                ans -= stack[-1]
                stack.pop()
                continue

            elif op == 'D':
                res = stack[-1]*2
                
            else:
                res = int(op)
            stack.append(res)
            ans += res 
        return ans

          
    
        


        