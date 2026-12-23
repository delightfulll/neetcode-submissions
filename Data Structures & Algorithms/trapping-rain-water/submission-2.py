class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        prefix = [0] * n 
        suffix = [0] * n

        res = 0

        #make the prefix and suffix arrays
        prefixrunning = 0
        for i in range(n):
            prefixrunning = max(prefixrunning, height[i])
            prefix[i] =  prefixrunning

        postfixrunning = 0
        for i in range(len(height) -1, - 1, -1):
            postfixrunning = max(postfixrunning, height[i])
            suffix[i] = postfixrunning

        for i in range(n):
            water = min(prefix[i] , suffix[i]) - height[i]
            res += water

        return res
