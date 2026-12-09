class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Given array of length n, originally sorted in ascending order

        now has been rotated between 1 and n times.

        note that an array of len 6, if you rotated 4 times, it moves the four last elements to beginning

        if you rotate array 6 times, it produces the original array

        find a solution that can return minimum element in o(log n) time?

        Input: nums = [3,4,5,6,1,2]
        Output: 1

        Rotation examples on smaller list:

        [1,2,3,4] x4
        [4,1,2,3] x1
        [3,4,1,2] x2
        [2,3,4,1] x3

        Has a left sorted and right sorted

        is left sorted if prev element is less than right
        is right sorted if right is less than left

        """

        l,r = 0, len(nums) - 1
        res = math.inf
        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            mid = (r + l + 1) // 2
            res = min(res, nums[mid])
            # at the left sorted
            if nums[mid] >= nums[l]:
                l = mid + 1
            
            else:
            
                r = mid - 1
        return res
        



        