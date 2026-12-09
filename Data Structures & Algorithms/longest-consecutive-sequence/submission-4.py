class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        return len of longest consecutive sequence
        of elements that can be formed

        immediately thinking of a sliding window streak
        [2,20,4,10,3,4,5]

        [2,3,4,4,5,10,20]

        o(n)

        [2,3,4,5,10,20]
        [2,3,6,7,8,10,20]

        sorting is out of the picture

        [2,20,10,3,4,5]



        """

        seen = set()
        best = 0
        for num in nums:
            seen.add(num)

        for num in seen:
            streak = 1
            while (num + 1) in seen:
                streak +=1
                num +=1
            best = max(best, streak)
        return best