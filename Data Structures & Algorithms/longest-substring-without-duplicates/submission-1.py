class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = i 
        seen = set()
        res = 0
        streak = 0
        while j < len(s):
            if s[j] not in seen:
                seen.add(s[j])
                streak += 1
                res = max(res,streak)
                j+=1
            else:
                seen.remove(s[i])
                i+=1
                streak -=1
                if i > j:
                    j = i
        return res
                