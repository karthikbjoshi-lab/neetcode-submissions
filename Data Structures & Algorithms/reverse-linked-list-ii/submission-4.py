# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy=ListNode(0,head)
        left_prev=dummy

        for _ in range(left-1):
            left_prev=left_prev.next

        prev=None
        cur=left_prev.next

        for i in range(right-left+1):
            next_node=cur.next
            cur.next=prev
            prev=cur
            cur=next_node

        left_prev.next.next=cur
        left_prev.next=prev

        return dummy.next