class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #used for O(1) lookup speed
        numset = set(nums)

        length = 0
        longest = 0

        for num in numset:
            if num - 1 not in numset:
                #this is the start of a sequence
                #resets the length after each new sequence
                length = 1

                while num + length in numset:
                    length += 1
            
            #at the end of the sequence check if this is the longest        we have so far
            #max(4, 0)
            longest = max(length, longest)

        
        return longest