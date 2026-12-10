# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen=set()
        dummy=ListNode(0,head)
        curr=dummy
        while curr.next:
            if curr.next.val not in seen:
                seen.add(curr.next.val)
                curr=curr.next
            else :
                curr.next=curr.next.next
        return dummy.next