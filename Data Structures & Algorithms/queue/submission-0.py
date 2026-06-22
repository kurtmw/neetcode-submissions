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
        if self.head.next == self.tail:
            return True
        
        return False

    def append(self, value: int) -> None:
        new_node, prev, next = Node(value), self.tail.prev, self.tail
        new_node.prev, new_node.next = prev, next
        prev.next, next.prev = new_node, new_node

    def appendleft(self, value: int) -> None:
        new_node, prev, next = Node(value), self.head, self.head.next
        new_node.prev, new_node.next = prev, next
        prev.next, next.prev = new_node, new_node

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        
        node, prev, next = self.tail.prev.val, self.tail.prev.prev, self.tail
        prev.next, next.prev = next, prev

        return node

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        
        node, prev, next = self.head.next.val, self.head, self.head.next.next
        prev.next, next.prev = next, prev

        return node
