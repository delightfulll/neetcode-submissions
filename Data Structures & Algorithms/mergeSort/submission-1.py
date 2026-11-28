# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.mergeSortHelper(pairs, 0 , len(pairs) - 1)

    #defining helper function 
    def mergeSortHelper(self, pairs, s, e):
        #initial base case
        if e - s + 1 <= 1:
            return pairs
        #prevents overflow error

        m = (s + e) // 2 #defining mid index

        
        #sorting
        self.mergeSortHelper(pairs, s, m)
        self.mergeSortHelper(pairs, m + 1, e)
        self.merge(pairs, s, m, e)

        return pairs

    def merge(self, arr, s, m, e):
        L = arr[s: m+ 1]
        R = arr[m + 1: e + 1]
        #define pointers
        #redefine the ending and mid
        i = 0
        j = 0 
        k = s
        #merging the two arrays 
        while i < len(L) and j < len(R):
            #making algorithm stable and making it so elements order are maintained
            if L[i].key <= R[j].key:
                #want the entire element to be in the new array 
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            
            k += 1
        
        while i < len(L):
            arr[k] = L[i]
            i += 1 
            k += 1
    
        while j < len(R):
            arr[k] = R[j]
            j += 1 
            k += 1


    


