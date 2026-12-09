# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        cur = head
        seen = defaultdict(int)
        while cur:
            if cur.val in seen and cur.next is seen[cur.val]:
                return True
            seen[cur.val] = cur.next
            cur = cur.next
        return False