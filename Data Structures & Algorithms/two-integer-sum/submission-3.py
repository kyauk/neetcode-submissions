class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for num in nums:
            idx1 = nums.index(num)
            goal = target - num
            if goal in nums[idx1 + 1:]:
                idx2 = nums.index(goal, idx1 + 1)
                return [idx1, idx2]