class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #add each number and its corresponding index to the hashmap
        #need index later
        hashmap = {}
        
        for i in range(len(nums)):

            #check if the complement exists for this number iteration, look up by value
            complement = target - nums[i]   
            if complement in hashmap:
                #return current iteration and its complement if exists
                return [hashmap[complement], i] 

            else:
                hashmap[nums[i]] = i
        
        return 

