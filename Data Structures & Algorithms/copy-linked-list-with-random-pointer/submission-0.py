"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_node=head
        d={}

        while old_node:
            d[old_node]=Node(old_node.val)
            old_node=old_node.next

        d[None]=None

        new_head=d[head]
        
        cur=head
        
        while cur:
            d[cur].next=d[cur.next]
            d[cur].random=d[cur.random]

            cur= cur.next
            

        return new_head
