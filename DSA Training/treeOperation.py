class BSTNode:
    def __init__(self, data):
        self.data = data
        self.leftChild = None
        self.rightChild = None



def insertNode(rootNode, nodeValue):
    if rootNode.data==None:
        rootNode.data = nodeValue
    elif nodeValue <= rootNode.data:
        if rootNode.leftChild is None:
            rootNode.leftChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.leftChild, nodeValue)

        
    else:
        if rootNode.rightChild is None:
            rootNode.rightChild = BSTNode(nodeValue)
        else:
            insertNode(rootNode.rightChild, nodeValue)

def searchNode(rootNode,nodeValue):
    if rootNode.data == nodeValue:
        print("The value is found")
    elif nodeValue < rootNode.data:
        if rootNode.leftChild.data == nodeValue:
            
            print("Value is found")
        else:
            searchNode(rootNode.leftChild,nodeValue)
            

    else:
        if rootNode.rightChild.data == nodeValue:
            
            print("Value is found")
        else:
            searchNode(rootNode.rightChild,nodeValue)
            
       



def preOrdertraversal(rootNode):
    if not rootNode:
        return
    print(rootNode.data, end=" ")
    preOrdertraversal(rootNode.leftChild)
    preOrdertraversal(rootNode.rightChild)

def inOrdertraversal(rootNode):
    if not rootNode:
        return
    
    inOrdertraversal(rootNode.leftChild)
    print(rootNode.data, end=" ")
    inOrdertraversal(rootNode.rightChild)

def postOrdertraversal(rootNode):
    if not rootNode:
        return
    
    postOrdertraversal(rootNode.leftChild)
    postOrdertraversal(rootNode.rightChild)
    print(rootNode.data, end=" ")
    

        
newBST = BSTNode(None)
insertNode(newBST, 70)
insertNode(newBST, 50)
insertNode(newBST, 90)
insertNode(newBST, 30)
insertNode(newBST, 60)
insertNode(newBST, 80)
insertNode(newBST, 100)
insertNode(newBST, 20)
insertNode(newBST, 40)
insertNode(newBST, 10)

print("Preoder ->",end=" ")
preOrdertraversal(newBST)
print("InOrder ->", end=" ")
inOrdertraversal(newBST)
print("PostOrder ->", end=" ")
postOrdertraversal(newBST)
searchNode(newBST,110)