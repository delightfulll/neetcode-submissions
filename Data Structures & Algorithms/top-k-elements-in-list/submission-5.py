class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #buckets to store each one
        buckets = [[] for i in range(len(nums) + 1)]

        count = {}

        #store final array for return
        res = []

        #fill the hashmap with our counts of arrays 
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for val, count in count.items():
            #allocate the correct elements
            buckets[count].append(val)

       #count backwards at end bec we want two largest
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)

                #break here
                if len(res) == k:
                    return res

        return