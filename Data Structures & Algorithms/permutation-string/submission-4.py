class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #s1 window size
        k = len(s1)
        L = 0
        counts1 = {}
        counts2 = {}
        #populate the hashmap for s1
        for c in s1:
            counts1[c] = 1 + counts1.get(c, 0)

        for R in range(len(s2)):
            #else add R to the hashmap
            counts2[s2[R]] = 1 + counts2.get(s2[R], 0)

            #if windowsize exceeds the window size for s1, shift window
            if R - L + 1 > k:
                #remove the freq in the hashmap
                counts2[s2[L]] -= 1
                #move the window
                L += 1
            if R - L + 1 == k:
                inclusion = True
                for char, freq in counts1.items():
                    #key might exist in s1, but not s2
                    if counts1[char] != counts2.get(char, 0):
                        inclusion = False
                        #move on to the next window
                        break

                if inclusion == True:
                    return True
            

        return False
            



