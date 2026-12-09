class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
            """
            nums: [int]


            Goal: return the length of longest sequence of numbers formed
            Requirement: a sequence can only be true if each int > 1 than prev

            Write in O(n)

            EX:

            Input: nums = [2,20,4,10,3,4,5]
            bc len([2,3,4,5]) == 4
            Output: 4

            2,20,4,10,3,4,5

            have each element as starting element, and if len(cur) > len(result)
            """
            longest = 0
            nums_set = set(nums)
            for num in nums_set:
                if (num - 1) not in nums_set:
                    length = 1
                    while (num + length) in nums_set:
                        length +=1
                    longest = max(longest, length)
            return longest