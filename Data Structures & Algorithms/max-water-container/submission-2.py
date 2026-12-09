class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        integer array heights where heights[i] represents height of ith bar

        may choose any two bars to form a container. return max amount of 
        water a container can store

        
        """

        # brute force method:
        result = 0
        for i in range(len(heights)):
            for j in range(i+1, len(heights)):
                h = min(heights[i], heights[j])
                total = h * abs(j - i)
                result = max(total,result)
        return result




