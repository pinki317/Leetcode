class MyCircularDeque:

    def __init__(self, k: int):
        self.deq=[0]*k
        self.k=k
        self.front=0
        self.rear=k-1
        self.currentcount=0
        

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.front=(self.front-1+self.k)%self.k
        self.deq[self.front]=value
        self.currentcount+=1
        return True
        

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.rear=(self.rear+1)%self.k
        self.deq[self.rear]=value
        self.currentcount+=1
        return True
        

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.front=(self.front+1)%self.k
        self.currentcount-=1
        return True
        

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.rear=(self.rear-1+self.k)%self.k
        self.currentcount-=1
        return True
        

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.deq[self.front]
        

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.deq[self.rear]
        

    def isEmpty(self) -> bool:
        return self.currentcount==0
        

    def isFull(self) -> bool:
        return  self.currentcount==self.k
        


# Your MyCircularDeque object will be instantiated and called as such:
# obj = MyCircularDeque(k)
# param_1 = obj.insertFront(value)
# param_2 = obj.insertLast(value)
# param_3 = obj.deleteFront()
# param_4 = obj.deleteLast()
# param_5 = obj.getFront()
# param_6 = obj.getRear()
# param_7 = obj.isEmpty()
# param_8 = obj.isFull()