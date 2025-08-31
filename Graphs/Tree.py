from collections import deque
class Node:
    def __init__(self, data, left = None, right = None):
        self.data = data
        self.left = left
        self.right = right
def BuildTree():
    kata = int(input("Enter the Data : "))
    if kata == -1 :
        return None
    node = Node(kata)
    print(f"Enter the left of {kata} : ")
    node.left = BuildTree()
    print(f"Enter the right of {kata} : ")
    node.right = BuildTree()
    return node
def PreorderTraversal(root):
    if root == None:
        return
    print(root.data)
    PreorderTraversal(root.left)
    PreorderTraversal(root.right)
def PostOrderTraveral(root):
    if root == None:
        return
    PostOrderTraveral(root.left)
    PostOrderTraveral(root.right)
    print(root.data)
def Inorder(root):
    if root ==None:
        return
    Inorder(root.left)
    print(root.data)
    Inorder(root.right)
def bfs(root):
    q = deque()
    q.append(root)
    while q:
        a = q.pop()
        print(a.data)
        if a.left:
            q.append(a.left)
        if a.right:
            q.append(a.right)
    return

def iterative_preorder(root):
    stack = []
    stack.append(root)
    while stack:
        a = stack.pop()
        print(a.data)
        if a.right:
            stack.append(a.right)
        if a.left:
            stack.append(a.left)
    return
def BuildBST(root, key):
    if root == None:
        return Node(key)
if __name__ == "__main__":

    a = BuildTree()
    print("Preorder")
    PreorderTraversal(a)
    print("Postorder")

    PostOrderTraveral(a)
    print("Inorder")

    Inorder(a)
    print("BFS")

    bfs(a)
    print("Preorder")

    iterative_preorder(a)




