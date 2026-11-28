class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        #have pointer start at beginning
        #have pointer start at second
        #find the max element to the right of the left pointer
        #replace it with that element
        #increment the left pointer and keep the right pointer always one step past left

        n = len(arr)
        res = [0] * n

        for i in range(n):
            maxnum = -1
            for j in range(i + 1, n):
                #find the max here
                maxnum = max(maxnum, arr[j])

        #at the end replace the last element with -1
            res[i] = maxnum
        return res
                



        