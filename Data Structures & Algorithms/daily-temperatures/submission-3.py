class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        """
        int array of integers which each int represents the temperature on the ith day

        return result where each element is the # of days after the ith day before a warmer
        temperature appears on a future day

        if there is no day in the future where a warmer temp will appear for the ith day, set
        it as 0

        immediate rxns: can't sort as index are important information

        if we brute force, we are looking at information we saw already, how can we only need
        to see this once? thinking immediately about a set and looking at last seen index

        problem with this is set is unordered so we don't know if the temperature we've seen
        is before the day i
        """

        # stack approach

        stack = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                cand_idx = stack.pop()
                res[cand_idx] = abs(i - cand_idx)
            stack.append(i)

        return res
            


        
