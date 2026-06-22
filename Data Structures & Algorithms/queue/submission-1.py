class Node:

    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class Deque:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def isEmpty(self) -> bool:
        return self.head.next == self.tail

    def append(self, value: int) -> None:
        new_node = Node(value)
        prev = self.tail.prev
        next = self.tail

        new_node.prev = prev
        new_node.next = next

        prev.next = new_node
        next.prev = new_node

    def appendleft(self, value: int) -> None:
        new_node = Node(value)
        prev = self.head
        next = self.head.next

        new_node.prev = prev
        new_node.next = next

        prev.next = new_node
        next.prev = new_node

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        
        val = self.tail.prev.val
        prev = self.tail.prev.prev
        next = self.tail

        prev.next = next
        next.prev = prev

        return val

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        
        val = self.head.next.val
        prev = self.head
        next = self.head.next.next

        prev.next = next
        next.prev = prev

        return val
