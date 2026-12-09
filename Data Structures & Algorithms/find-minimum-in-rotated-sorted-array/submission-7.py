class Solution:
    def findMin(self, nums: List[int]) -> int:
        best = math.inf
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            best = min(best, nums[mid])
            # sorted in correct direction
            if nums[mid] < nums[r]:
                r = mid - 1
            else:
                l = mid + 1
        return best