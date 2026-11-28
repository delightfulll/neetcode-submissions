class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []

        res = []
        for x, y in points:
            distance = math.sqrt((x ** 2) + (y ** 2))

            heap.append([distance, x, y])



        heapq.heapify_max(heap)

        while len(heap) > k:
            dist, x, y = heapq.heappop_max(heap)

        for dist, x, y in heap:
            res.append([x,y])

        return res
        

        