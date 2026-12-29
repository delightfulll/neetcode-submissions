class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        length = 0
        L = 0
        for R in range(len(s)):
            #both L, R start at p

            #if check if the new element is in the hashset (s[R])
            while s[R] in seen:
                #remove L, and increment L
                seen.remove(s[L])
                L += 1
            
            #add the new element s[r] to the hashset
            seen.add(s[R])
            length = max(length, len(seen))


        return length

        
        