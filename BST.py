class Node:
    def __init__(self, data, left = None, right = None):
        self.data = data
        self.left = left
        self.right = right
def BuildBst(root, key):
    if root == None:
        return Node(key)
    if root.data == key:
        return
    if root.data > key:
        root.left = BuildBst(root.left, key)
    if root.data < key:
        root.right = BuildBst(root.right, key)
    return root
def Inorder(root):
    if root ==None:
        return
    Inorder(root.left)
    print(root.data)
    Inorder(root.right)

def get_succ(node):
    node = node.right
    while node and node.left:
        node = node.left
    return node

def delete(node, x):
    if node is None:
        return node
    if node.data > x:
        node.left = delete(node.left, x)
    elif node.data < x:
        node.right = delete(node.right, x)
    else:
        if node.right is None:
            return node.left
        if node.left is None:
            return node.right
        succ = get_succ(node)
        node.data = succ.data
        node.right = delete(node.right, succ.data)
    return node
if __name__ == "__main__":
    root = None
    elements = [10, 5, 15, 3, 7, 12, 18]

    for key in elements:
        root = BuildBst(root, key)

    Inorder(root)
    root = delete(root,15)
    print("oo")
    Inorder(root)



