class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #keep k stationary and at the beginning
        #at the second iteration, check if the element is the same if so skip it
        #then solve two sum II
        res = []
        nums.sort()

        if not nums:
            return []

        for i, n in enumerate(nums):
            if i > 0 and n == nums[i - 1]:
                continue

            l = i + 1
            r = len(nums) - 1

            while l < r:
                threesum = nums[i] + nums[l] + nums[r]

                if threesum > 0:
                    r -= 1
                elif threesum < 0:
                    l += 1

                else:
                    #we found the threesum
                    res.append([nums[i], nums[l], nums[r]])
                    #move one of the pointers so we guranteed a new match
                    #initial condition
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res




                     