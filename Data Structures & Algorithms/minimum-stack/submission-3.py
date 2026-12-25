class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    #when pushing and popping update the min value
    def push(self, val: int) -> None:
        self.stack.append(val)
        #assume first val is min
        if not self.minstack:
            self.minstack.append(val)

        #else there are two check if the second number is the new min
        elif val < self.minstack[-1]:
            self.minstack.append(val)
        else:
            #append the minimim if its greater
            self.minstack.append(self.minstack[-1])

    def pop(self) -> None:
        #if min element is popped from stack 
        #the min will be the old min already added
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
