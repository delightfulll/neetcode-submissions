#sorted solution =
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #heap implementation
        heap = []
        for number in nums:
            heapq.heappush(heap, number)
            if len(heap) > k:
                heapq.heappop(heap)

        
        return heap[0]


        
        