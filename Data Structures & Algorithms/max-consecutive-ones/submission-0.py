class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        best = 0
        cur = 0
        for i in range(len(nums)):
            if i == 0:
                if nums[i] == 1:
                    cur += 1
                else:
                    cur = 0
            else:
                if nums[i] == 0:
                    cur = 0
                else:
                    cur += 1
            best = max(best,cur)
        
        return best
