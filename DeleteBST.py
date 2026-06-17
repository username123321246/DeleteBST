class Tree:
    def __init__(self, root):
        self.data = root
        self.leftchild = None
        self.rightchild = None

def InorderTraversal(root):
    if root.leftchild is not None:
        InorderTraversal(root.leftchild)
    print(root.data)
    if root.rightchild is not None:
        InorderTraversal(root.rightchild)


def Insert(root, x):
    if root is None:
        return Tree(x)
    if root.data > x:
        root.leftchild = Insert(root.leftchild, x)
    else:
        root.rightchild = Insert(root.rightchild, x)
    return root

def Search(root, key):
    if root.data == key:
        return root
    elif root.data > key and root.leftchild is not None:
        return Search(root.leftchild, key) 
    elif root.data < key and root.rightchild is not None:
        return Search(root.rightchild, key)
    else:
        return -1

def inorder_succesor(root):
    current = root
    while current.leftchild is not None:
        current = current.leftchild
    return current



def delete(root, x):
    if root is None:
        return root
    if x > root.data:
        root.rightchild = delete(root.rightchild, x)
    elif x < root.data:
        root.leftchild = delete(root.leftchild, x)
    else:
        if root.leftchild is None:
            temporary = root.rightchild
            root = None
            return temporary
        elif root.rightchild is None:
            temporary = root.leftchild
            root = None
            return temporary
        else:
            temporary = inorder_succesor(root)
            print(temporary.data)
            t = root.data
            root.data = temporary.data
            temporary.data = t
            root.rightchild = delete(root.rightchild, temporary.data)
    return root    




number = int(input("Please enter a number of nodes you want in the tree:"))
root = None
for i in range(number):
    y = int(input("Please enter the node value:"))
    root = Insert(root, y)

InorderTraversal(root)


n = int(input("Please enter a number to be deleted:"))
node = Search(root, n)
delete(root, n)
if node == -1:
    print("The element does not exist in the tree.")
else:
    InorderTraversal(root)
