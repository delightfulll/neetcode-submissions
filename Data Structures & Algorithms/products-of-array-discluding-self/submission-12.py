class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        #create the prefix array
        prefix = 1

        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]


        #create the postfix array
        postfix = 1

        #start from the end and update res to the pre existing res that has the prefix
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]


        return res



        










        