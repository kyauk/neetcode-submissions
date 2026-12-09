class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # Staircase Search

        # start at top right corner: if target > curr, go down ; if target < curr, go left
        

        n = 0
        m = len(matrix[0]) - 1

        while n < len(matrix) and m >= 0:
            curr = matrix[n][m]
            if curr == target:
                return True
            if curr > target:
                m -=1
                
            else: 
                n += 1
        return False

