class Solution:
    def isValid(self, s: str) -> bool:
        chars = {')':'(', '}':'{', ']': '['}
        stack = []

        for char in s:
            #we get to the first closing }
            if char in chars:
                #nothing to compare in the stack so we return False since no closing gets added
                if not stack:
                    return False

                element = stack.pop()

                #nothing in stack to compare to we return false
                #check and see if the popped element is the value of the closed key
                if chars[char] != element:
                    return False
            
            else:
                stack.append(char)

        #we reach the end so return True once stack is empty
        return not stack