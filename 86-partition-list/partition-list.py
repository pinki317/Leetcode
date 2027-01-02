# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        if not head:
            return None
        arr=[]
        curr=head
        while curr:
            if curr.val <x:
                arr.append(curr.val)
            curr=curr.next
        curr=head
        while curr:
            if curr.val>=x:
                arr.append(curr.val)
            curr=curr.next
        curr=head
        index=0
        while curr:
            curr.val=arr[index]
            index+=1
            curr=curr.next
        return head

        
        