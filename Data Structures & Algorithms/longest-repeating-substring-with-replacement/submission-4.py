class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        best = 0
        l = 0
        r = 0
        
        while r < len(s):
          freq[s[r]] += 1
          len_window = r - l + 1
          if len_window - max(freq.values()) <= k:
            best = max(best, len_window)
          else:
            freq[s[l]] -= 1
            l += 1
          r += 1
        return best
