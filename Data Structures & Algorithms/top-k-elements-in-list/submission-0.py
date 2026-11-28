class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #create buckets
        frequency = [[] for i in range(len(nums) + 1)]
        #create hashmap to count occurances
        occurances = {}

        for i in range(len(nums)):
            #add it to the hashmap
            occurances[nums[i]] = 1 + occurances.get(nums[i], 0)

        #loop through the hashmap and place the values inside of the array
        for n, c in occurances.items():
            #there could be multiple
            frequency[c].append(n)

        #res array to return
        res = []
        #loop through frequency array backwards to get max
        for i in range(len(frequency) - 1, 0, -1):
            #ints in nums list so just loop normally
            for j in frequency[i]:
                res.append(j)

            if len(res) == k:
                return res