class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #using kadane's algo

        maxsum = nums[0]
        currsum = 0
        
        for n in nums:
            #take the currsum of what we have or get rid of it if its negative
            currsum = max(currsum, 0)

            #add n to currsum 
            currsum += n
            maxsum = max(maxsum, currsum)


        return maxsum
        