class Solution:
    def isValid(self, s: str) -> bool:
        """
        given string s, which consists of the following chars listed,

        return true if s is a valid string

        s is a valid string iff 
            1. every open bracket is clsoed by the same type of close bracket
            2. open brackets are closed in correct order
            3. every close bracket has corresponding open bracket of same type
        """
        stack = []
        pairs = {
            "(": ")",
            "[": "]",
            "{": "}",
        }
        for ch in s:
            if ch in pairs.keys():
                stack.append(ch)
            else:
                if not stack:
                    return False
                else:
                    cand = stack.pop()
                    if pairs[cand] != ch:
                        return False
        
        if stack:
            return False
        return True