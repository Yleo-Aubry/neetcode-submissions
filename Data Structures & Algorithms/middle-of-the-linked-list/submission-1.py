# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy=head
        l=0
        while dummy:
            dummy=dummy.next
            l+=1
        m=l//2
        for _ in range(m):
            head=head.next
        return head
