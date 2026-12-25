class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numstack = []

        for token in tokens:
            if token == '+':
                value1 = int(numstack.pop())
                value2 = int(numstack.pop())
                res = value1 + value2
                numstack.append(res)

            elif token == '-':
                value1 = int(numstack.pop())
                value2 = int(numstack.pop())
                res = value2 - value1
                numstack.append(res)

            elif token == '*':
                value1 = int(numstack.pop())
                value2 = int(numstack.pop())
                res = value1 * value2
                numstack.append(res)

            elif token == '/':
                value1 = int(numstack.pop())
                value2 = int(numstack.pop())
                res = int(value2 / value1)
                numstack.append(res)
            
            else:
                numstack.append(token)

        return int(numstack[-1])

