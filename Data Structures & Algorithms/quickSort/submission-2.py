# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.quicksorthelper(pairs, 0, len(pairs) - 1)
        return pairs

    def quicksorthelper(self, pairs, s, e):
        #initial base case for 0
        if e - s + 1 <= 1:
            return pairs
        #defining pivot value to be last element
        pivot = pairs[e]
        #shows what element we need to place next
        left = s
        #looping throught the elements
        for i in range(s, e):
            #checking if it's less than pivot switching the position now with the left pointer
            if pairs[i].key < pivot.key:
                tmp = pairs[left]
                pairs[left] = pairs[i]
                pairs[i] = tmp

                #increment left pointer
                left += 1
            #move the pivot between left and right sorted
        #the pivot needs to be swiched after the swap so outside
        pairs[e] = pairs[left]
        pairs[left] = pivot

            #sortleftside
        self.quicksorthelper(pairs, s, left - 1)
        self.quicksorthelper(pairs, left + 1, e)
        return pairs


        