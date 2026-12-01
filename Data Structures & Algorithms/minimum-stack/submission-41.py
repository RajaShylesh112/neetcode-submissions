class MinStack:

    def __init__(self):
        self.stack = []
        self.currmin = [] 

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.currmin == []: 
            self.currmin.append(val)
            return 
        if val <= self.currmin[-1]: 
            self.currmin.append(val) 
    
    def pop(self) -> None:
        x = self.stack.pop() 
        if self.currmin is None : 
            return 
        if self.currmin[-1] == x : 
            self.currmin.pop()
        
                    

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.currmin[-1]
        
