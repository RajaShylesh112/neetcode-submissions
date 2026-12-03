class Node: 
    def __init__(self, val):
        self.val = val 
        self.next = None  
class Queue: 
    def __init__(self): 
        self.head = None 
        self.tail = None 
        self.size = 0 
    def enqueue(self, val): 
        node = Node(val)
        if self.head == None: 
            self.head = Node(val)
            self.tail = self.head
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1   
    def dequeue(self): 
        if self.head is None : 
            return None 
        temp = self.head.val  
        self.head = self.head.next
        self.size -=1  
        if self.head is None: 
            self.tail = None  
        return temp 
    def peek(self): 
        return self.head.val if self.head else None 
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        queue = Queue()
        for student in students: 
            queue.enqueue(student) 
        remaining = len(sandwiches)
        sandwich_index = 0 
        while remaining > 0: 
            rotations = 0 
            while rotations < remaining: 
                if queue.peek() == sandwiches[sandwich_index]: 
                    queue.dequeue()
                    remaining -= 1 
                    sandwich_index +=1
                    break
                queue.enqueue(queue.dequeue())
                rotations +=1   
            else: 
                break 
        return remaining   












        