# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        len = 0

        while curr:
            curr = curr.next
            len += 1
        
        x = len - n
        if x == 0:
            return head.next

        curr = head
        for i in range(len - 1):
            if i + 1 == x:
                curr.next = curr.next.next
                break
            curr = curr.next

        return head