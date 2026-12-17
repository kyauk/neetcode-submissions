class LinkedList:
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def get(self, index: int) -> int:
        if index >= self.size:
            return -1
        cnt = 0
        cur = self.head
        for _ in range(index):
            cur = cur.nxt
        return cur.val

    def insertHead(self, val: int) -> None:
        cur = self.head
        new_head = ListNode(val, cur)
        if cur is None:
            self.head = self.tail = new_head    
        else:
            self.head = new_head
        self.size += 1    

    def insertTail(self, val: int) -> None:
        new_tail = ListNode(val)
        if self.tail is None:
            self.head = self.tail = new_tail
        else:
            self.tail.nxt = new_tail
            self.tail = new_tail
        self.size += 1

    def remove(self, index: int) -> bool:
        if index >= self.size:
            return False
        if index == 0:
            self.head = self.head.nxt
            self.size -=1
            if self.size == 0:
                self.tail = None
            return True


        cur = self.head
        for _ in range(index - 1):
            cur = cur.nxt
        removed = cur.nxt
        cur.nxt = removed.nxt
        if removed == self.tail:
            self.tail = cur
        self.size -=1
        return True

    def getValues(self) -> List[int]:
        res = []
        cur = self.head
        while cur is not None:
            res.append(cur.val)
            cur = cur.nxt
        return res

class ListNode:
    def __init__(self, val: int, nxt=None):
        self.val = val
        self.nxt = nxt
