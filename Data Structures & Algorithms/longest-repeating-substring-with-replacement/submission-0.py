class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        seen = defaultdict(int)
        for r in range(len(s)):
            seen[s[r]] += 1
            change = (r-l + 1) - max(seen.values())
            print(seen)
            if change <= k:
                res = max(res, r - l + 1)
            else:
                seen[s[l]] -= 1
                l += 1
        return res