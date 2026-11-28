# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        #visits parent last
        res = []

        def dfs(node, nodes):
            if not node:
                return
            dfs(node.left, nodes)
            dfs(node.right, nodes)
            nodes.append(node.val)
        

        dfs(root, res)
        return res