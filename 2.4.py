class c_Queue():
    def__init__(self,max):
        self.list=[]*max
        self.front=-1
        self.rear=-1
        self.max=max
    def ins (self,x):
        if self.front==-1:
            self.front=0
            self.rear=0
            self.list[0]=x
            return
        if(self.rear+1)%self.max==self.front:
            print("Queue is full")
            return
            self.rear=(self.rear+1)%self max
            self.list[self.rear]=x
    def delete (self):
        if self.front==-1:
            print("Queue is empty") 
            return
        if self.rear==self.front:
            k=self.list[self.front]
            self.front=-1
            self.rear=-1
            return k 
            k=self.list[self.front]
            self.front+=1
            return k 


   def is_empty(self):
       return self.front==-1

    def is_full(self):
        return (self.return+1)%self.max=0 self.front

    def show_valid(self):
        if self.rear>=front:
            for i in range(self.front,self.rear.max,1)
                 print(self.list[i])
        else:
            for i in range (self.front,self.max,1):
                print(self.list[i])
            for i in range (0,self.rear+1):
                print(self.list[i])
