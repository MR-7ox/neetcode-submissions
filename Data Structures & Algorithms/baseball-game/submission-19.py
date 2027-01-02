class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == '+':
                res = stack[-1] +stack[-2]


            elif op == 'C':
                stack.pop()
                continue



            elif op == 'D':
                res = stack[-1]*2
                
            

            else:
                res = int(op)
            stack.append(res)
        return sum(stack)

          
    
        


        