class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            """
            We have an nums = [int] * len(nums)

            The goal is to return the length of the longest consecutive sequence of elements

            Input: nums = [2,20,4,10,3,4,5]

            nums sorted: [2,3,4,5,10,20]
            Output: 4

            The key idea here is to check if something could possibly be the start element,
            therefore you check if (num - 1 ) is in the index, then you just start a streak until 
            there is no more consecutive digits

            You'd want to get rid of dupes, so use a set

            """

            nums = set(nums)
            result = 0
            for num in nums:
                if (num - 1) not in nums:
                    streak = 1
                    while (num + 1) in nums:
                        streak += 1
                        num += 1
                    result = max(result, streak)
            return result