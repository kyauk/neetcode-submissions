class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i,anchor in enumerate(nums):
          if anchor > 0:
            break
          l = i + 1
          if i > 0 and anchor == nums[i - 1]:
            continue
          r = len(nums) - 1
          while l < r:
            total = anchor + nums[l] + nums[r]
            if total == 0:
              res.append([anchor, nums[l], nums[r]])
              l += 1
              while nums[l] == nums[l - 1] and l < r:
                l += 1
            elif total > 0:
              r -= 1
            else:
              l += 1
        return res