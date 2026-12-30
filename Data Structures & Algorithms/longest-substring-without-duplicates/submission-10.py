class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        L = 0
        longest = 0
        
        #{a,(space),b, 
        for R in range(len(s)):
            #L is the elements added, R are the new elements being added
            while s[R] in seen:
                #remove the left one and add the new right one
                seen.remove(s[L])
                L += 1

            #add it to the set
            seen.add(s[R])
            #print(seen)

            #calculate the max of the current longest and the current window
            longest = max(longest, len(seen))

        return longest

