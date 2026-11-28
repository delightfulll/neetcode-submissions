class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #make a hashmap for each string
        if len(s) != len(t):
            return False

        counts = {}
        countt = {}


        #add it to the hashmap, loop through one bc they have to be same length 
        for i in range(len(s)):
            counts[s[i]] = 1 + counts.get(s[i], 0)
            countt[t[i]] = 1 + countt.get(t[i], 0)


        #loop through one hashmap, bc same lengthand compare it to the others at the end

        #trick, use .get bc a key might exist in s, that may not exist in t, yet
        for key, val in counts.items():
            #compare same key of both, want to exist when first instance of false
            if counts[key] != countt.get(key, 0):
                return False


        #if it exists has to be true
        return True 


        