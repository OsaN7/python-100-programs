from collections import deque

class Node:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def preorder(n):
    return [n.value] + preorder(n.left) + preorder(n.right) if n else []

def inorder(n):
    return inorder(n.left) + [n.value] + inorder(n.right) if n else []

def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.value] if n else []

def level_order(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            out.append(node.value)
            queue += [node.left, node.right]
    return out

tree = Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(6)))
print("Preorder: ", preorder(tree))
print("Inorder:  ", inorder(tree))
print("Postorder:", postorder(tree))
print("Levels:   ", level_order(tree))
