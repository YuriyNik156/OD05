class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def inorder(node):
    if node is not None:
        inorder(node.left)
        print(node.value)
        inorder(node.right)
