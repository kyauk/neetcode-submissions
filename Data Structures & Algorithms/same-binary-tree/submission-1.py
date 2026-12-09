# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def traverse(self, node, arr):
            if node is None:
                arr.append("null")
                return
            arr.append(node.val)
            traverse(self, node.left, arr)
            traverse(self, node.right, arr)

        
        arr1 = []
        arr2 = []
        traverse(self, p, arr1)
        traverse(self, q, arr2)

        print(arr1)
        print(arr2)
        return arr1 == arr2