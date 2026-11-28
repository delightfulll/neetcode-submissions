class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #loop thorough each word
        #make a hashmap for each word, key will be the letters of the word, value will be list of words
        #loop through the final hashmap, appand all values to a final list or return the values as a list, since its already a list

        hashmap = defaultdict(list)
        for string in strs:
            count = [0] * 26
            for c in string:
                count[ord(c) - ord('a')] += 1
        
            #accessing a key here that doesn't exist, instead of assinging
            hashmap[tuple(count)].append(string)


        return list(hashmap.values())


        