class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #keep going until one stone is remaining

        #list comprehension
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            x = heapq.heappop(stones)
            y = heapq.heappop(stones)

            if x < y:
                heapq.heappush(stones, x - y)



        return -stones[0] if stones else 0
        
