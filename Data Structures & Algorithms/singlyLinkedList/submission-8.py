class LinkedNode:
    def __init__(self, value=None):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        if index == 0:
            if self.head is None:
                return -1
            else:
                return self.head.value if self.head.value is not None else -1
        curr = self.head
        while index > 0:
            if curr.next:
                curr = curr.next
                index -= 1
            else:
                return -1
        return curr.value

    def insertHead(self, val: int) -> None:
        new_node = LinkedNode(val)
        new_node.next = self.head
        self.head = new_node
        if self.head.next is None:
            self.tail = self.head
        
        print(self.getValues())

    def insertTail(self, val: int) -> None:
        new_node = LinkedNode(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        print(self.getValues())

    def remove(self, index: int) -> bool:
        if index == 0:
            if self.head is None:
                return False
            else:
                self.head = self.head.next
                return True
        
        curr = self.head
        while index > 1:
            if curr.next is not None:
                curr = curr.next
                index -= 1
            else: 
                return False
                
        if curr.next:
            if curr.next == self.tail:
                if curr.next.next:
                    self.tail = curr.next.next
                else:
                    self.tail = curr
            curr.next = curr.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        arr = []
        curr = self.head
        while curr:
            arr.append(curr.value)
            curr = curr.next
        
        return arr

