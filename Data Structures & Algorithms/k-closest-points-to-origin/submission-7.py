class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        #keep track of elements
        heap = []
        for point in points:
            #calculate the distance
            x = point[0]
            print(x)
            y = point[1]
            print(y)
            distance = x**2 + y**2
            #push it into the heap 
            heapq.heappush(heap, (-distance, point))    

            #check if its greater than k
            if len(heap) > k:
                heapq.heappop(heap)
            
            #we now have the kth closes points

        res = []
        for distance, point in heap:
            res.append(point)

        return res
            
        