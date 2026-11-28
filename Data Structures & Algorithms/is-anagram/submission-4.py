class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        counts = {}
        countt = {}

        for letter in s:
            counts[letter] = 1 + counts.get(letter, 0)

        
        for letter in t:
            countt[letter] = 1 + countt.get(letter, 0)

        #loop throigh both hashmaps

        for key in counts:
            if counts[key] != countt.get(key, 0):
                return False

        return True