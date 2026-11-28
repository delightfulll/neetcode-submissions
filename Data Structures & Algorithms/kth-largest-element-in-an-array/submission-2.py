#quick select algorithm
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k
        def quickSelect(l, r):
            pivot, p = nums[r], l
            #check if its less than the pivot
            for i in range(l, r):
                #swap with itself
                if nums[i] <= pivot:
                    #[1,2,3,7]
                    nums[p], nums[i] = nums[i], nums[p]
                    p += 1
                
            #swap right
            nums[p], nums[r] = nums[r], nums[p]

            #search right
            if p > k: return quickSelect(l, p - 1)
            #search left
            elif p < k: return quickSelect(p + 1, r)

            #the pivot should be the kth element
            else: return nums[p]

        return quickSelect(0, len(nums) - 1)
        