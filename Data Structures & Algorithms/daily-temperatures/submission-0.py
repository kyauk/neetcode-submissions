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

        # brute force:
        res = []
        for i, cur_temp in enumerate(temperatures):
            for j, temp_cand in enumerate(temperatures[i+1:]):
                if cur_temp < temp_cand:
                    res.append(j + 1)
                    break
                if j+i + 1 == len(temperatures) - 1:
                    res.append(0)
            if i == len(temperatures) - 1:
                res.append(0)
        return res