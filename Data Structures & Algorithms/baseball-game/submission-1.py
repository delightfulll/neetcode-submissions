class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for operation in operations:


            if operation == "+":
                if stack:
                    temp1 = stack[-1]
                    temp2 = stack[-2]

                    temp3 = temp1 + temp2
                    stack.append(temp3)

            elif operation == 'D':
                if stack:
                    temp1 = stack[-1]
                    double = temp1 * 2
                    stack.append(double)

            elif operation == "C" :
                if stack:
                    temp = stack.pop()

            else:
                stack.append(int(operation))

        return sum(stack)



        