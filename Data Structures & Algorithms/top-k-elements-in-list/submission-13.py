class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = defaultdict(int)
        for i in range(len(nums)):
            #add to hashmap
                freq[nums[i]] = 1 + freq.get(nums[i], 0)

        #add it to num    
        num = [[] for i in range(len(nums) + 1)]
        for number, count in freq.items():
            num[count].append(number)

    
        for i in range(len(num) - 1, -1, -1):
            for number in num[i]:
                res.append(number)
                if len(res) == k:
                    return res