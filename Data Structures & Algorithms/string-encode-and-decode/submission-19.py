class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for string in strs:
            #4#string
            encoded = encoded + str(len(string)) + "#" + string
        return encoded


    def decode(self, s: str) -> List[str]:
        #4hello
        res = []
        #get the length int first
        i = 0
        while i < len(s):
            #need j pointer to get length
            j = i
            #get to the first letter value
            while s[j] != "#":
                j += 1
            # j: we are at # in #Hello
            #5#hello5#world
            length = int(s[i:j]) #5

            #j + length + 1 ends at 5#hello becuse of + 1
            word = s[j + 1: j + length + 1]
            res.append(word)

            #i goes to 5 in 5#world
            i = j + length + 1

        return res
