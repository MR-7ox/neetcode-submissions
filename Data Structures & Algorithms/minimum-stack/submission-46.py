class MinStack:

    def __init__(self):
        self.minstack = []
        self.minarray = []
        
        

    def push(self, val: int) -> None:
        self.minstack.append(val)
        if not self.minarray:
            self.minarray.append(val)
        elif self.minarray[-1] >= val:
            print(val)
            self.minarray.append(val)
        
        return 
        



        

    def pop(self) -> None:
        a = self.minstack.pop()
       
        if self.minarray[-1] == a:
            self.minarray.pop()
            
            
        return 



        

    def top(self) -> int:
        return self.minstack[-1]
        

    def getMin(self) -> int:
        
        return self.minarray[-1]



        
