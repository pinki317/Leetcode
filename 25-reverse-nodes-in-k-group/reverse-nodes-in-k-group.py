# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or k==1:
            return head
        dummy=ListNode(0)
        dummy.next=head
        prevgroup=dummy
        while True:
            kth=prevgroup
            for _ in range(k):
                kth=kth.next
                if not kth:
                    return dummy.next
            groupnext=kth.next
            prev=groupnext
            curr=prevgroup.next
            while curr!=groupnext:
                nxt=curr.next
                curr.next=prev
                prev=curr
                curr=nxt
            temp=prevgroup.next
            prevgroup.next=kth
            prevgroup=temp
        