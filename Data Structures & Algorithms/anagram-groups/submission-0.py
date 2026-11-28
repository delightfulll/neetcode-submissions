class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        for word in strs:
            #need a count array for each word
            count = [0] * 26
            for c in word:
                #we make the count array for each word
                count[ord(c) - ord('a')] += 1

            #for the word, we now need to check if the array matches

            res[tuple(count)].append(word)
        


        return list(res.values())
        