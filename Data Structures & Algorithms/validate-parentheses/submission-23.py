class Solution:
    def isValid(self, s: str) -> bool:
        # time and space complexity = O(n)
        stack = []
        closeToOpen = {
        "]":"[", 
        "}":"{",
        ")":"("}

        # for all the characters in s
        for c in s:
            # if the character is a closing bracket
            if c in closeToOpen:
                # is the opening bracketed nested properly in the stack
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            #if its an open bracket
            else:
                stack.append(c)
        return not stack