class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #loop through each string and each letter for that string
        words = defaultdict(list)

        for string in strs:
            #make a hashmap key: the letters in the word, val: list of words with the same letter
            count = [0] * 26
            for c in string:
                #for 26 letters
                count[ord(c) - ord("a")] += 1
        
        #add the array to the hashset now
            words[tuple(count)].append(string)


        #could also do list res.values()
        res = []
        for key, val in words.items():
            res.append(val)


        return res