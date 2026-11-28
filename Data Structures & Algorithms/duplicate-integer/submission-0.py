class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}
        for num in nums: 
            count[num] = 1 + count.get(num, 0)


        for num, counter in count.items():
            if count[num] > 1:
                return True


        return False
        