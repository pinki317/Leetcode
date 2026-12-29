# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if left==right:
            return head
        dummy=ListNode(0)
        dummy.next=head
        prevleft=dummy

        for _ in range(1,left):
            prevleft=prevleft.next
        curr=prevleft.next
        prev=None

        for _ in range(right-left+1):
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        leftNode=prevleft.next
        prevleft.next=prev
        leftNode.next=curr
        return dummy.next