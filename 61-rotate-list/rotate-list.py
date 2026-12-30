# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        curr=head
        len=1
        while curr.next:
            curr=curr.next
            len+=1
        k%=len
        if k==0:
            return head
        curr.next=head
        steps=len-k
        newcurr=head
        for _ in range(1,steps):
            newcurr=newcurr.next
        newhead=newcurr.next
        newcurr.next=None
        return newhead


        