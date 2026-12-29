class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        #have a sliding window
        #have a temp array to add the numbers in the sliding window
        #calculate the average of the temp array 
        #check if its greater than threshold
        #if it yes, add it to res
        #keep going 

        L = 0
        running = 0 
        res = 0
        for R in range(len(arr)):
            running += arr[R]

             #if window goes out of bounds
            if (R - L + 1) > k:
                running -= arr[L]
                L += 1


            if (R - L + 1) ==  k:
                #calculate the average
                avg = running / k
                if avg >= threshold:
                    res += 1


        return res
            
