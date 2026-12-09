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
        for i,a in enumerate(nums):
            # need negative numbers to have a sum of 0
            if a > 0:
                break
            if i > 0 and a == nums[i-1]:
                continue
            # start two pointer process
            j,k = i + 1, len(nums) - 1
            while j < k:
                tSum = nums[j] + nums[k] + a
                if tSum > 0:
                    k -=1
                elif tSum < 0:
                    j+=1
                else:
                    res.append([a,nums[j],nums[k]])
                    j += 1
                    k -=1
                    while nums[j] == nums[j - 1] and j < k:
                        j +=1
        return res
