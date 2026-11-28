# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#iterative dfs solution
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []

        n = 0
        curr = root

        while curr or stack:
            #add to stack so we can pop
            while curr:
                stack.append(curr)
                #keep going left
                curr = curr.left
        
        #once curr is null go right
            #setting curr equal to node that was just popped
            curr = stack.pop()
            n += 1
            if n == k:
                return curr.val

            curr = curr.right
        