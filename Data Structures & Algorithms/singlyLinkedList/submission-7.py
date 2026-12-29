class LinkedList:
    
    def __init__(self):
        self.size = 0
        self.head = None
        self.tail = None

    
    def get(self, index: int) -> int:
        if index >= self.size:
            return -1
        idx = self.head
        for _ in range(index):
            idx = idx.nxt
        return idx.val

    def insertHead(self, val: int) -> None:
        # Case 1, nothing in linked list
        if self.size == 0:
            self.head = self.tail = Node(val, None)
            self.size+=1
        # Case 2, at least 1 item in linked list
        else:
            new_head = Node(val, self.head)
            self.head = new_head
            self.size+=1

    def insertTail(self, val: int) -> None:
        # if nothing
        if self.size == 0:
            self.head = self.tail = Node(val, None)
            self.size += 1
        # if at least one node
        else:
            idx = self.head
            # iterate to node before last node
            for _ in range(self.size - 1):
                idx = idx.nxt
            new_tail = Node(val, None)
            idx.nxt = new_tail
            self.tail = new_tail
            self.size += 1

    def remove(self, index: int) -> bool:
        # if index is greater or equal than the size (out of bounds)
        # ex is empty list and trying to remove index 0, or size=2, remove index 2
        if index >= self.size:
            return False
        # if there is only the head node
        if self.size == 1:
            self.head = self.tail = None
            self.size -= 1
            return True
        idx = self.head
        # if index is 0:
        if index == 0:
            # just remove head
            new_head = idx.nxt
            self.head = new_head
            self.size -=1
            return True
        # rest of the cases
        for _ in range(index - 1):
            idx = idx.nxt
        temp = idx.nxt
        idx.nxt = idx.nxt.nxt
        if temp == self.tail:
            self.tail = idx
        self.size -=1
        return True
        

    def getValues(self) -> List[int]:
        arr = []
        idx = self.head
        for _ in range(self.size):
            arr.append(idx.val)
            idx = idx.nxt
        return arr
        

class Node:

    def __init__(self, val, nxt):
        self.val = val
        self.nxt = nxt