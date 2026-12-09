class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        intuition is this: given your current index, you've seen something before, and you know what's ahead. you want to multiply
        those two things together, since you are being asked for total product disregarding current index

        [1, 2, 4, 6]

        @ index 2 we've seen 1 and 2, and we keep track of that. then we just multiply by whatever is up ahead on the road

        want to first create a seen array that showcases what we've seen in product format up until that curretn index. 

            if seen nothing, let it be 1 since we are multiplying
        """
        res = [0] * len(nums)
        seen = [0] * len(nums)
        ahead = [0] * len(nums)
        prev = 1
        seen[0] = ahead[len(ahead) - 1] = 1 
        for i in range(1, len(seen)):
            prev *= nums[i - 1]
            seen[i] = prev
        post = 1
        for i in range(len(ahead) - 2, -1, -1):
            post *= nums[i + 1] 
            ahead[i] = post
        
        for i in range(len(res)):
            res[i] = seen[i] * ahead[i]

        return res

