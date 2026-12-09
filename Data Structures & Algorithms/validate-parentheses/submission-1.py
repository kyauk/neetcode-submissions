class Solution:
    def isValid(self, s: str) -> bool:
        """
        Given string s with the following characters

        s is valid if and only if

        1. every open bracket is closed by the same type of closed bracket
        2. Open brackets are closed in the correct order
        3. Every close bracket has a corresponding open bracket of same type

        true if so, false otherwise
        

        Input: s = "([{}])"
        Output: true

        """
        stack = []
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        for c in s:
            if c in pairs:
                if stack and pairs[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
