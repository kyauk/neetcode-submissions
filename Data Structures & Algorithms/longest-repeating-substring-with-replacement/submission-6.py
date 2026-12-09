class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Base Case: 
        1) Have n characters between our two pointers, record what we've seen.
        2) Then we want to find the max seen element and add k. If that total
           is >= than our current length, then we are golden. logic behind this
           is that this is how many characters we can replace with the dominant 
           character and that's the max length we can achieve if we replace the 
           other, if any, characters with the dominant type
        3) If length of our total is less than our length of string, then we want to collapse
           our window until it works out again.

        Our right pointer is going to act as our explorer
        """
        best = 0
        l, r = 0, 0
        seen = defaultdict(int)
        while l <= r and r < len(s):
          seen[s[r]] += 1
          total = max(seen.values()) + k
          # if total is geq to length of window:
          if total >= (r - l + 1):
            best = max(best, r - l + 1)
          else:
              seen[s[l]] -= 1
              l += 1
          r+=1 
        return best
