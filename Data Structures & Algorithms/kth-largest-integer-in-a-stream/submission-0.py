#using a min heap
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.minHeap = nums

        #make into heap here, bc it returns None, don't want to initialize to none
        heapq.heapify(self.minHeap)

        #make sure we only k elements in the heap
        while len(self.minHeap) > self.k:
            #[0,1,2,3,4], k = 3, we don't need 1, so pop the minumum each time
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        
        #add it to the heap
        heapq.heappush(self.minHeap, val)

        #check if its the kth largest now but may be initialized 
        #to less than k elements, so check only if its greater
        if len(self.minHeap) > self.k:
            #pop the minimum bc we don't need it
            heapq.heappop(self.minHeap)


        #kth largest will be at the begininng
        return self.minHeap[0]


        