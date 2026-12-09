class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seen = {}
        for char in s:
            if char not in seen:
                seen[char] = 1
            else:
                seen[char] += 1
        for char in t:
            if seen.get(char, 0) == 0:
                return False
            else:
                seen[char] -= 1
        return True