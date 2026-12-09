class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        seen = set()
        streak = 0
        l = 0
        r = 0
        while r < len(s):
          if s[r] not in seen:
            seen.add(s[r])
            streak += 1
            best = max(best, streak)
            r += 1
          else:
            seen.remove(s[l])
            l += 1
            streak -= 1
        return best

            

