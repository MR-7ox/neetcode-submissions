class Solution:
    def calPoints(self, operations: List[str]) -> int:
        self.arr = []
        for i in operations:
            if i == '+':
                a = self.arr[-1]
                b = self.arr[-2]
                res = a + b
            
            elif i == 'C':
                self.arr=self.popped()
                continue
                
            
            elif i == 'D':
                a = self.arr[-1]
                res = 2*a
            
            else:
                res = i
            
            self.push(int(res))
            print(self.arr)

        return sum(self.arr)
        

    def push(self,i):
        self.arr.append(i)
        
    def popped(self):
        self.arr.pop()
        return self.arr    
    
        


        