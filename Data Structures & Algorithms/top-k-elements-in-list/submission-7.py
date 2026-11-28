class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        frequent = [[] for i in range(len(nums) + 1)]
        #keep track of the frequency of each nums
        count = {}
        res = []

        for num in nums:
            #mapping num:count
            count[num] = 1 + count.get(num, 0)
        

        #append count:num to bucket
        for num, count in count.items():
            frequent[count].append(num)

        for i in range(len(frequent) - 1, 0, -1):
            for num in frequent[i]:
                res.append(num)
                
                #after the second addition, it will check
                if len(res) == k:
                    return res

        
        return

