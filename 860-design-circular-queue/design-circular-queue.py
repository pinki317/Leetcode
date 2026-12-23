class MyCircularQueue:

    def __init__(self, k: int):
        self.que=[0]*k
        self.k=k
        self.front=0
        self.rear=k-1
        self.currentcount=0

        

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        if self.isEmpty():
            self.front=self.rear=0
            self.que[self.rear]=value
            self.currentcount+=1
            return True
        self.rear+=1
        self.currentcount+=1
        self.rear=self.rear %self.k
        self.que[self.rear]=value
        return True

        
        
        

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.que[self.front]=-1
        self.currentcount-=1
        self.front+=1
        self.front=self.front% self.k
        return True
        

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.que[self.front]
        

    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.que[self.rear]

        

    def isEmpty(self) -> bool:
        return self.currentcount==0
        

    def isFull(self) -> bool:
        return self.currentcount==self.k
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()