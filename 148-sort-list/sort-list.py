# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None
        arr=[]
        curr=head
        while curr:
            arr.append(curr.val)
            curr=curr.next
        arr.sort()
        curr=head
        index=0
        while curr:
            curr.val=arr[index]
            index+=1
            curr=curr.next
        return head
        