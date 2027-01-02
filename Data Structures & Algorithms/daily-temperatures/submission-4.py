class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            #stack will hold temperatures that need to be processed
            #process then add to stack after
            #store the indexes and find the difference to get the index of the
            #higher temp

            #[(30, 0)]
            while stack and temperatures[i] > temperatures[stack[-1]]:
                #the current one is greater, so pop then find the index
                prev_index = stack.pop()
                res[prev_index] = i - prev_index
            
            
            stack.append(i)

            #the current element needs to be processed too

        return res
