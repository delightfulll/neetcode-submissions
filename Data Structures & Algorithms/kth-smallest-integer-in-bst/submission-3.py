# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#heap solution
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        heap = []

        def dfs(node, k):
            if not node:
                return

            #traverse left first
            dfs(node.left, k)

            heapq.heappush_max(heap, node.val)

            #pop while heap is > k
            while len(heap) > k:
                heapq.heappop_max(heap)
            #then traverse right

            dfs(node.right, k)


        dfs(root, k)

        return heap[0]


            