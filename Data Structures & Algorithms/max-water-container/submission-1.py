class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        i = 0
        j = len(heights) - 1
        result = 0

        while  i < j:
            h = min(heights[i], heights[j])
            diff = j - i
            result = max(result, h * diff)
            if heights[i] >= heights[j]:
                j -= 1
            else:
                i += 1
        return result