class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #have an array to store prefix
        prefix = [1] * len(nums)
        sufix = [1] * len(nums)
        res = []

        for i in range(1, len(nums)):
            prefix[i] = nums[i - 1] * prefix[i - 1]

        #start at the end and build the suffix sum
        for i in range(len(nums) - 2, -1, - 1):
            sufix[i] = nums[i + 1] * sufix[i + 1] 


        #prefix at current i contains left sum excluding current index
        #suffex at current i contains right sum excluding current index
        for i in range(len(prefix)):
            res.append(prefix[i] * sufix[i])


        return res


        
