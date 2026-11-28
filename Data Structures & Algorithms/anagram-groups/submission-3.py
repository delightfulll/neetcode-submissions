class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #group by anagram, then append to list
        words = defaultdict(list)
        
        for word in strs:
            #want to reset every time (start fresh)
            count = [0] * 26
            for letter in word:
                #add the array's ascii values to the array
                count[ord(letter) - ord('a')] += 1
           
        #append the word with the matching array values values
            words[tuple(count)].append(word)

        #add each list to the final list
        return list(words.values())
                
