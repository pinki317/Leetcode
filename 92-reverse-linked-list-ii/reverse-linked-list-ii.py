# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        list=[]
        curr=head
        while curr:
            list.append(curr.val)
            curr=curr.next
        i=left-1
        j=right-1
        while i<j:
            temp=list[i]
            list[i],list[j]=list[j],list[i]
            i+=1
            j-=1
        curr=head
        index=0
        while curr:
            curr.val=list[index]
            index+=1
            curr=curr.next
        return head
        