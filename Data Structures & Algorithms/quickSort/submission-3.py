# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSortHelper(pairs, 0, len(pairs) - 1)
        return pairs

    #quicksort method
    def quickSortHelper(self, pairs, s, e):
        #this is the base case to check if we have one element left
        if e - s + 1 <= 1:
            return 

        left = s
        pivot = pairs[e]
        for i in range(s, e):
            if pairs[i].key < pivot.key:
                #swap with s pointer
                pairs[left], pairs[i] = pairs[i], pairs[left]
                left += 1
        #at the end swap the s with the pivot
        pairs[e], pairs[left] = pairs[left], pivot

        #sort left
        self.quickSortHelper(pairs,s, left - 1)

        #sort right
        self.quickSortHelper(pairs, left + 1, e)
        