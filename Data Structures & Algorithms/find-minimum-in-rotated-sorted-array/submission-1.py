class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        def BinarySearch(arr: List[int]) -> List[int]:
            mid = len(arr) // 2
            left = arr[0:mid]
            right = arr[mid:len(arr)]

            if left[-1] > right[-1]:
                return right
            else:
                return left


        arr = nums.copy()
        while len(arr) > 1:
            arr = BinarySearch(arr)
        return arr[0]