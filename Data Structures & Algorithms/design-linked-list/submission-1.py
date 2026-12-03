class LLNode:
    def __init__(self, val):
        self.val = val
        self.next = None


class MyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        cur = self.head
        for _ in range(index):
            cur = cur.next

        return cur.val

    def addAtHead(self, val: int) -> None:
        node = LLNode(val)
        node.next = self.head
        self.head = node

        if self.size == 0:
            self.tail = node

        self.size += 1

    def addAtTail(self, val: int) -> None:
        node = LLNode(val)

        if self.size == 0:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return

        if index == 0:
            self.addAtHead(val)
            return

        if index == self.size:
            self.addAtTail(val)
            return

        prev = self.head
        for _ in range(index - 1):
            prev = prev.next

        node = LLNode(val)
        node.next = prev.next
        prev.next = node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        if index == 0:
            self.head = self.head.next
            self.size -= 1

            if self.size == 0:
                self.tail = None
            return

        prev = self.head
        for _ in range(index - 1):
            prev = prev.next

        node_to_delete = prev.next
        prev.next = node_to_delete.next

        if index == self.size - 1:
            self.tail = prev

        self.size -= 1