class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        #exclusive so we store the prefix first, then update the prefix/postfix
        #optomized solution
        #put value then update prefix/postfix after putting in value with nums

        #have a res array
        res = [1] * len(nums)

        #assuming prefix and postfix are both at 1
        prefix = 1
        #go thorough nums and calculate the prefix
        for i in range(len(nums)):
            #compute prefix first
            #since there are no values we dont need to compute what was
            #in there at first
            res[i] = prefix
            #then update prefix
            prefix *= nums[i]

        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            #compute the res with postfix so far
            res[i] *= postfix
            postfix *= nums[i]

        return res


