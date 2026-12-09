class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        integer array heights where heights[i] represents height of ith bar

        may choose any two bars to form a container. return max amount of 
        water a container can store

        
        """

        # brute force method:
        i, j = 0, len(heights) - 1
        res = 0
        while i < j:
            l = abs(j - i)
            h = min(heights[i],heights[j])
            area = l*h
            res = max(res, area)
            if heights[i] > heights[j]:
                j-=1
            else:
                i+=1

        return res
        




