class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0 
        r = len(heights) - 1
        res = 0
        while l < r:
            #find the area
            area = (r - l) * min(heights[l], heights[r])

            res = max(res, area)

            #check if l is smaller than right we want l to be bigger or same size as r
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        
        return res
            
        
    