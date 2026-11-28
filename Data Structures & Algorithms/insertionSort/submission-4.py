# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        n = len(pairs)
        res = []
        for i in range(n):
        #initializing j pointer and this is the element before i (to the left of i)
            j = i - 1 
            while j >= 0 and pairs[j].key > pairs[j + 1].key:
                #swap
                pairs[j], pairs[j+1] = pairs[j + 1], pairs [j]
                #decrease j pointer because you need to see if it compares to previous cases too
                j -= 1
            #append after exiting loop
            res.append(pairs[:])
        return res
