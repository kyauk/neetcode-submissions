class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        return output where output[i] is product of all the elements of nums, except nums[i]
        guaranteed to fit in a 32 bit integer
        bonus: can you solve in O(n) without division operation?

        Input: nums = [1,2,4,6]
        Output: [48,24,12,8]

        brute-force approach:
        literally find the product,
        then for each element, new output is product divided by such [i]
        output = []
        # brute force
        for i in range(len(nums)):
            prod = 1
            for j in range(len(nums)):
                if j != i:
                    prod *= nums[j]
            output.append(prod)
        return output
        """
        results = []
        pre = []
        suf = []
        for i in range(len(nums)):
            prod = 1
            prod_ = 1
            for j in range(i):
                prod *= nums[j]
            pre.append(prod)
            for k in range(i+1,len(nums)):
                prod_ *= nums[k]
            suf.append(prod_)
            results.append(pre[i] * suf[i])
        return results


        
