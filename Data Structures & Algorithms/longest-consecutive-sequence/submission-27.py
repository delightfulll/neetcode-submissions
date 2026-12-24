class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #convert to set for constant look up time
        numbers = set(nums)
        
        longest = 0 
        for num in numbers:
            #check and see if the element - 1 in the set
            if num - 1 in numbers:
                continue
         
            #we found a first iteration of the sequence 
            sequence = 1
            while num + sequence in numbers:
                sequence += 1
            
            longest = max(longest, sequence)

    
        return longest

