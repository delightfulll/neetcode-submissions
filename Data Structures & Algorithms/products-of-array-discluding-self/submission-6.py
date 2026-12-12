class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #have an array for the prefix
        #have an array for the suffix
        prefix = [1] * len(nums)
        postfix = [1] * len(nums)
        res = [1] * len(nums)

        #using inclusive prefix sums
        prefixcum = 1
        for i in range(len(nums)):
            prefixcum *= nums[i]
            prefix[i] = prefixcum

        postfixcum = 1
        #start from the end
        for i in range(len(nums) - 1, -1, -1):
            postfixcum *= nums[i]
            postfix[i] = postfixcum
    

        #to return the product except itself
        #we need the prefix at current nums[i] 1 before 
        #we need the postfix at current nums[i] 1 after
        for i in range(len(nums)):        
            if i == 0: 
                res[i] = postfix[i + 1]

            #i is index 1 and above
            elif i == len(nums) - 1:
                res[i] = prefix[i - 1]

            else: 
                res[i] = prefix[i - 1] * postfix[i + 1]

        return res
        




