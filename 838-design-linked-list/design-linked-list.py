class Node:
    def __init__(self, val=0):
        self.val = val
        self.next = None


class MyLinkedList:

    def __init__(self):
        self.head = None

    def get(self, index: int) -> int:
        curr=self.head
        for _ in range(index):
            if curr is None:
                return -1
            curr=curr.next
        if curr is None:
            return -1
        return curr.val
    

    def addAtHead(self, val: int) -> None:
        NewNode=Node(val)
        NewNode.next=self.head
        self.head=NewNode
        return 
        

    def addAtTail(self, val: int) -> None:
        NewNode=Node(val)
        if self.head is None:
            self.head=NewNode
            return 
        curr=self.head
        while curr.next:
            curr=curr.next
        curr.next=NewNode
        


    def addAtIndex(self, index: int, val: int) -> None:
        if index<0:
            return 
        if index==0:
            self.addAtHead(val)
            return 
        curr=self.head
        for _ in range(index-1):
            if not curr:
                return
            curr=curr.next
        if not curr:
            return 
        NewNode=Node(val)
        NewNode.next=curr.next
        curr.next=NewNode




    def deleteAtIndex(self, index: int) -> None:
        if index <0 or not self.head:
            return None
        if index==0:
            self.head= self.head.next
            return
        curr=self.head
        for _ in range(index-1):
            if not curr:
                return 
            curr=curr.next
        if not curr  or not curr.next:
            return 
        curr.next=curr.next.next


        