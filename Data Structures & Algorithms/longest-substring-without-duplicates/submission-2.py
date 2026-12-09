class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        seen = set()
        left = 0
        right = left
        streak = 0
        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])
                streak += 1
                right += 1
                best = max(best,streak)
            else:
                seen.remove(s[left])
                left += 1
                streak -=1
                if left > right:
                    right = left
        return best

