import sys
class Queue:
    def __init__(self, size):
        self.myQueue = [] #creating Queue
        self.queueSize = size

    def isFull(self):
        if len(self.myQueue)==size:
            return True
        else:
            False

    def enQueue(self,value):
        if self.isFull():
            print("Queue is Full")
        else:
            self.myQueue.append(value)

    def display(self):
        print(self.myQueue)

    def isEmpty(self):
        if (self.myQueue)== []:
            return True
        else:
            return False
        
    def deQueue(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            self.myQueue.pop(0)

    def peek(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            print(self.myQueue[0])

    def deleteQueue(self):
        self.myQueue = None








    

size = int(input("Enter the size of queue:"))
obj = Queue(size)
print("Queue has created:")

while True:
    
    print("1. Enqueue Operation")
    print("2. Display Queue")
    print("3. Dequeue Operation")
    print("4. Peek Operation")
    print("5. Delete Queue")
    print("6. Exit")
    choice = int(input("Enter your Choice:"))

    if choice==1:
        value = int(input("Enter a value:"))
        obj.enQueue(value)

    if choice==2:
        obj.display()

    if choice==3:
        obj.deQueue()

    if choice==4:
        obj.peek()

    if choice==5:
        obj.deleteQueue()


    if choice==6:
        sys.exit()
   