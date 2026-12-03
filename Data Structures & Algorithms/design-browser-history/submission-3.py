class Node:
    def __init__(self, val ):
        self.val = val 
        self.next = None 
        self.prev = None 

class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = Node(homepage)
        self.tail = self.head 
        self.pointer = self.head   

    def visit(self, url: str) -> None:
        temp = Node(url)
        self.tail = self.pointer  
        if self.tail == self.head: 
            self.head.next = temp 
            temp.prev = self.head 
            self.tail = temp  
        else: 
            self.tail.next = temp 
            temp.prev = self.tail
            self.tail = temp
        self.pointer = self.tail 

    def back(self, steps: int) -> str:
        if self.head == None : 
            return None 
        if self.head == self.tail: 
            return self.head.val 
        cur = self.pointer 
        for _ in range(steps):  
            if cur.prev: 
                cur= cur.prev
        self.pointer = cur
        return cur.val 
                        
    def forward(self, steps: int) -> str:
        if self.head == None: 
            return None 
        if self.head == self.tail: 
            return self.head.val 
        cur = self.pointer
        for _ in range(steps): 
            if cur.next: 
                cur = cur.next 
        self.pointer = cur 
        return cur.val 
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)