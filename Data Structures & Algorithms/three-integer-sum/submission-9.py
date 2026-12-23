class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #have a fixed element a, then solve normally with two sum
        nums.sort()
        #check if a is the same as before the value before it on iteration two
        res = []
        #initially i will be at index 0 
        i = 0
        while i < len(nums) - 2:
            while i > 0 and i < len(nums) - 2 and nums[i] == nums[i - 1]:
                i += 1

            #set up two pointers

            l = i + 1
            r  = len(nums) - 1

            while i < l < r:
                threesum = nums[i] + nums[l] + nums[r]

                if threesum < 0: 
                    l += 1

                elif threesum > 0: 
                    r -= 1

                else:
                    #we found the values
                    res.append([nums[i], nums[l], nums[r]])
                    #we only need to check one side because it will be a unique match if its not the same
                    l += 1
                    #l should never cross r
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

            i += 1
        return res


        
        
        