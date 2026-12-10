# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        l=0
        dum=head
        while dum.next:
            dum=dum.next
            l+=1
        c=0
        p=head
        while c<(l+1)//2:
            dum2=head
            for _ in range(l-c):
                dum2=dum2.next
            if p.val!=dum2.val:
                return False
            c+=1
            p=p.next
        return True

