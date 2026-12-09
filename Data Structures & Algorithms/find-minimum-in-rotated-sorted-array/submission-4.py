class Solution:
    # Recursive Solution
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

    """def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        res = nums[0]

        while l <= r:
            mid = (l + r) // 2
            res = min(res, nums[mid])
            # if we're in a pretty good sort already
            if nums[mid] < nums[r]:
                r = mid - 1
            else:
                l = mid + 1
        return res"""