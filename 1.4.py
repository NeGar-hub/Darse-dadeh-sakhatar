class Queue:
     def__init__(self,max=100):
        self.list=[]*max
        self.front=-1
        self.rear=-1
    def insert(self,x):
        if self.rear>=len self.list -1:
            print("Queue is full")
            return
        if self.front==-1
           self.front=0
           self.rear=0
           self.list[0]=x
           return
           self.rear+=1
           self.list[self.rear]=x1
    def Del(self):
        if self.front==-1:
            print("Queue is empty")
            return
        if self.front==self.rear:
            k= self.list[self.front]
            self.front+=1
            return k 