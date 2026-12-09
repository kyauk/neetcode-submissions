class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        XYYX, k = 2
        want to update our seen
        want to see if our len(window) - max_val <= k therefore we can still change
        if so we can keep going (increase right pointer)
        if not, we shift left pointer
        if left > right, we reset by setting left = right, and right += 1
        """
        seen = defaultdict(int)
        left = right = 0
        best = 0
        while right < len(s):
            seen[s[right]] += 1
            len_window = right - left + 1
            if len_window - max(seen.values()) <= k:
                best = max(best, len_window)
                
            else:
                seen[s[left]] -= 1
                left += 1
            right += 1
        return best