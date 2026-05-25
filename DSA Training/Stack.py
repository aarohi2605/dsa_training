import sys
class Stack:
    def __init__(self):
        self.myStack = [] #creating Stack

    def push(self,value):
        self.myStack.append(value)
        print("Element push")

    def display(self):
        print(self.myStack)

    def inEmpty(self):
        if self.myStack == []:
            return True
        else:
            return False
        
    def pop(self):
        if self.inEmpty():
            print("Stack is empty")
        else:
            print(self.myStack.pop())

    def peek(self):
        if self.inEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack[-1])

    def deleteStack(self):
        self.myStack = None

    
obj = Stack()
print("Stack has created:")
while True:
    
    print("1. Push Operation")
    print("2. Display Stack")
    print("3. Pop Operation")
    print("4. Peek Operation")
    print("5. Delete Stack")
    print("6. Exit")
    choice = int(input("Enter your Choice:"))
    if choice==1:
        value = int(input("Enter value to push in stack:"))
        obj.push(value)
    elif choice==2:
        obj.display()
    elif choice==3:
        obj.pop()
    elif choice==4:
        obj.peek()
    elif choice==5:
        obj.deleteStack()
    else:
        sys.exit()
