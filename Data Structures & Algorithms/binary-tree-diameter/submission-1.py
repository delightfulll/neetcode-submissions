# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0
        def dfs(node):

            nonlocal diameter
            if not node:
                return 0

            #calculate the left height of the left subtree
            left = dfs(node.left)
            #calculate the right height of the right subtree
            right = dfs(node.right)

            #calculate the diameter in the current node because it could be bigger than the one at root with the max diameter and the current one
            diameter = max(diameter, left + right)

            return 1 + max(left, right)

            
        dfs(root)
        return diameter


        
