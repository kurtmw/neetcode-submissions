class Node:

    def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    
    def __init__(self):
        self.head = Node(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        curr = self.head.next
        i = 0

        while curr:
            if i == index:
                return curr.val
            curr = curr.next
            i += 1
        
        return -1

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head.next
        self.head.next = new_node

        if new_node.next == None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        self.tail.next = Node(val)
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        curr = self.head
        i = 0 

        while i < index and curr:
            curr = curr.next
            i += 1
        
        if curr and curr.next:
            curr.next = curr.next.next
            if not curr.next:
                self.tail = curr

            return True
        
        return False

    def getValues(self) -> List[int]:
        arr = []
        curr = self.head.next

        while curr:
            arr.append(curr.val)
            curr = curr.next
        
        return arr
