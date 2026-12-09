class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        for i in range(len(heights)):
            for j in range(len(heights)):
                total = abs(i-j) * min(heights[i], heights[j])
                result = max(result, total)
        return result