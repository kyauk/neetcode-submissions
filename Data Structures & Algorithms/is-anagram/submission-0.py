class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen, t_seen = {}, {}
        for char in s:
            if char not in seen:
                seen[char] = 0
            else:
                seen[char] += 1
        for char in t:
            if char not in t_seen:
                t_seen[char] = 0
            else:
                t_seen[char] += 1
        return seen == t_seen