class Node:
    def __init__(self,data):
        self.data = data #instance variable(5)
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def addNode(self,value):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.tail.next = self.node
            self.tail = self.node

    def display(self):
        while self.head is not None:
            print(self.head.data,'|','->',end=' ')
            self.head = self.head.next
        
    def addNodeBeginning(self,value):
        print("Add node in beginning")
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.node.next = self.head
            self.head = self.node

    def addNodeBetween(self,index,value):
        print("Add node in between")
        node = None(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        elif index==0:
            self.node.next =self.head
            self.head = self.node
        else:
            temp = self.head
            for _ in range(index-1):
                temp = temp.next
        self.node.next = temp.next
        temp.next = self.node
        

            
            

 

        

if __name__ == '__main__' :
    object = LinkedList()
    while True:
        print('1. Add Node LinkedList :')
        print('2. Add Node in Beginning:')
        print('3. Add Node in Between:')
        print('4. Add Node in End:')
        print('5. Display Linked List:')
        print('6. Exit:')
        ch  = int(input('Enter your choice:'))
        if ch==1:
            value = int(input('Enter value for Node:'))
            object.addNode(value)
            print('Node added successfully in single LinkedList:')

        elif ch==2:
            value = int(input('Enter value for Node:'))
            object.addNodeBeginning(value)

        elif ch==3:
            value = int(input('Enter value for Node:'))
            index = int(input('Enter index for Node:'))
            object.addNodeBetween(value,index)



        elif ch==5:
            object.display()

