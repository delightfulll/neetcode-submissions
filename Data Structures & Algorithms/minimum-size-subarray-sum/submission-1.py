class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        #minimum subarray, use sliding window
        total = 0 

        #finding the minimum, so always keep higher number
        length = float("inf")
        L = 0
        for R in range(len(nums)):
            #check the longest
            total += nums[R]
            #keep shrinking the window until we have a window length smaller 
            while total >= target:
                #calculate the length of the smallest window from our smallest to
                #the window we have now
                length = min(R - L + 1, length)
                #shrink the window
                total -= nums[L]
                L += 1

        return 0 if length == float("inf") else length
