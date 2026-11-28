# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        def preorder(node, nodes):
            if not node:
                return 

            nodes.append(node.val)
            preorder(node.left, nodes)
            preorder(node.right, nodes)



        preorder(root, res)
        return res 