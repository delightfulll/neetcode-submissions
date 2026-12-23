class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0 
        r = len(height) - 1
        
        #assuming right max and left max are at the beginning
        leftmax = height[l]
        rightmax = height[r]

        res = 0
        while l < r:
            if leftmax <= rightmax:
                l += 1
                leftmax = max(leftmax, height[l])
                water = leftmax - height[l]
                res += water

            else: 
                r -= 1
                rightmax = max(rightmax, height[r])
                water = rightmax - height[r]
                res += water

        return res
        