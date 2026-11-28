class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        heapq.heapify(nums)

        while len(nums) > k:
            heapq.heappop(nums)
        
        #we now have k elements
        return nums[0]
        