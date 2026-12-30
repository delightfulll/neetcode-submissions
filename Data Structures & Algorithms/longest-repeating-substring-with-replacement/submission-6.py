class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #O(n) solution
        longest = 0
        L = 0
        freq = {}

        for R in range(len(s)):
            freq[s[R]] = 1 + freq.get(s[R], 0)
            window = R - L + 1
            maxfreq = max(freq.values())
            
            #calculate the number of replacements needed
            replacements = window - maxfreq
            while replacements > k:
                #we need to shrink the window and update the hashmap
                freq[s[L]] -= 1
                L += 1
                window = R - L + 1
                maxfreq = max(freq.values())
                
                #calculate the number of replacements needed
                replacements = window - maxfreq 


            #calculate the longest window here
            longest = max(longest, R - L + 1)

        return longest


        



