class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

linkedList = LinkedList()

linkedList.head = Node(5)
second = Node(10)
third = Node(15)
fourth = Node(20)

#connection nodes
linkedList.head.next = second
second.next = third
third.next = fourth

#display linkedlist
while linkedList.head != None :
    print(linkedList.head.data,"|",linkedList.head.next,"->",end=" ")
    linkedList.head = linkedList.head.next 


