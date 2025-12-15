import unittest
from binary_search import binary_search
from binary_search_r import binary_search_r
from bst import makeBST

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Tests(unittest.TestCase):
    
    def test_binary(self):
        arr = [1, 3, 5, 7, 9]
        # IN ARRAY
        self.assertEqual(binary_search(arr, 1), 0)
        self.assertEqual(binary_search(arr, 5), 2)
        self.assertEqual(binary_search(arr, 9), 4)
        # NOT IN ARRAY
        self.assertEqual(binary_search(arr, 4), -1)
        # EMPTY
        self.assertEqual(binary_search([], 3), -1)

    def test_binary_r(self):
        arr = [1, 3, 5, 7, 9]
        # IN ARRAY
        self.assertEqual(binary_search_r(arr, 1, 0, len(arr)), 0)
        self.assertEqual(binary_search_r(arr, 5, 0, len(arr)), 2)
        self.assertEqual(binary_search_r(arr, 9, 0, len(arr)), 4)
        # NOT IN ARRAY
        self.assertEqual(binary_search_r(arr, 4, 0, len(arr)), -1)
        # EMPTY
        self.assertEqual(binary_search_r([], 3, 0, -1), -1)
    
    def isSameTree(self, p, q):
        if not p and not q:
            return True

        if p and q and p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        
        return False
    
    def test_bst(self):
        nums = [1, 2, 3, 4, 5]
        one = TreeNode(1)
        two = TreeNode(2)
        three = TreeNode(3)
        four = TreeNode(4)
        five = TreeNode(5)
        
        one.right = two
        two.right = three
        three.right = four
        four.right = five
        
        root = makeBST(nums)
        self.assertEqual(self.isSameTree(root, one), True)

if __name__ == "__main__":
    unittest.main()
