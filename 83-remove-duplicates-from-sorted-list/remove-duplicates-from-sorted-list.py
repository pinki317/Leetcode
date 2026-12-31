# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None
        arr=[]
        curr=head
        while curr:
            if  not arr or arr[-1]!=curr.val:
                arr.append(curr.val)
            curr=curr.next
        curr=head
        for i in range(0,len(arr)):
            curr.val=arr[i]
            if i==len(arr)-1:
                curr.next=None
            else:
                curr=curr.next
        return head

        