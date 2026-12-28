# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        len=0
        curr=head
        while curr:
            len+=1
            curr=curr.next
        middle=len//2
        curr=head
        for i in range(0,middle):
            curr=curr.next
        return curr
        