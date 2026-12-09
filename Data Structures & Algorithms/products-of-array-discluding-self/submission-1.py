class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        Array of int -> nums [1,2,3...,n]

        Goal: return output array where output[i] is the product of all elements of nums, except nums[i]

        Example: 

        Input: nums = [1,2,4,6]
        Output: [48,24,12,8]
        

        1. We loop every num, and that current num is target
        2. We then multiply every other number, except for target by saying if current num is target
        skip
        3. Put it in a new list and return

        [1,2,4,6]

        2*4*6
        1*4*6
        1*2*6
        1*2*4

        2*4*6
        4*6
        6
        1

        1, 1, 2*1, 4*2*1
        """
        result = []
        pre = 1
        post = 1
        # making the foundation with a forward pass
        for i in range(len(nums)):
            result.append(pre)
            pre *= nums[i]
        for j in range(len(nums)):
            result[len(nums) - 1 - j] *= post
            post *= nums[len(nums) - j - 1]
        return result
            

        


        
