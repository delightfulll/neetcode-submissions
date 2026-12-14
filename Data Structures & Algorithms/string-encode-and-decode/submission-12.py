class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "#" + string

        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        #we want to get to the delimeter

        #keep going until i has reached end of string 
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
                #we are at the delimeter
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j

        return res

                




        