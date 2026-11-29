# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        i=1
        f=head

        while f.next:
            f=f.next
            i+=1

        if i==1:
            head=None
            return head

        if n==i:
            return head.next

        cur,prev=head.next,head
        j=1
        while cur:
            if i-j==n:
                cur=prev.next.next
                prev.next=prev.next.next
                
                return head

            cur=cur.next
            prev=prev.next
            j+=1

        



        
