class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        nums = [int]
        return all triplets where nums[i] + nums[j] + nums[k] == 0
        where i j and k are all distinct

        [-4,-1,-1,0,1,2]
        """
        nums.sort()
        res = []
        for i in range(len(nums)):
            a = nums[i]
            if a > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = -a
            j,k = i + 1, len(nums) - 1
            while j < k:
                s = nums[j] + nums[k]
                if s == target:
                    res.append([a,nums[j],nums[k]])
                    k -= 1
                    j += 1
                    while nums[j] == nums[j - 1] and j < k:
                        j += 1
                elif s > target:
                    k -=1
                else:
                    j += 1 
            
        return res
            