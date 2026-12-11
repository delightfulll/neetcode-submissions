class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #heap solution
        freq = {}
        for number in nums:
            #add to hashmap
            freq[number] = 1 + freq.get(number, 0)

        heap = []
        res = []

        #add the dict values to the heap
        for number, count in freq.items():
            heapq.heappush(heap, (count, number))
            if len(heap) > k:
                #pop the least one since we want the kth largest
                heapq.heappop(heap)

        for count, number in heap:
            res.append(number)

        return res


