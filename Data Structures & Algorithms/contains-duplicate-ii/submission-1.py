class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        L = 0
        

        for R in range(len(nums)):
            #check the pointer difference
            if R - L > k:
                #remove the first element in the set     
                window.remove(nums[L])
                #increment L
                L += 1

            #check if its in the set
            if nums[R] in window:
                return True

            window.add(nums[R])


        return False