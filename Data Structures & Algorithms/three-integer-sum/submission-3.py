class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        #keep k fixed
        k = 1
        while k < len(nums) - 1:
            #check all combinations with k involved
            i = 0
            j = len(nums) - 1
            while i < k < j:
                total = nums[i] + nums[j] + nums[k]

                if total < 0:
                    i += 1

                elif total > 0:
                    j -=1 

                else:
                    #we found a match now check all others with that k
                    match = (nums[i], nums[j], nums[k])
                    res.add(match)
                    i += 1
                    j -= 1

            k += 1
        return [list(match) for match in res]
