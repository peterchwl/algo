class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def insertBST(root, val):
    
    if not root:
        return TreeNode(val)

    if val < root.val:
        root.left = insertBST(root.left, val)
    else:
        root.right = insertBST(root.right, val)

    return root


def makeBST(arr):
    root = None
    for i in arr:
        root = insertBST(root, i)
    return root