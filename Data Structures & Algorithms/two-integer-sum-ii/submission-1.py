class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        We are given arr of int sorted in non decreasing order (1, 2, 3,...,n)

        We want to return the indices of two numbers, that add up to a given target number where index1 < index2
       
       Example:

       Input: numbers = [1,2,3,4], target = 3
       
       Output: [1,2]

       
        """

        p1 = 0
        p2 = len(numbers) - 1

        while p1 != p2:
            result = numbers[p1] + numbers[p2]
            if result == target:
                return [p1+1,p2+1]
            if result > target:
                p2 -= 1
            else:
                p1 += 1
        return 0

        

