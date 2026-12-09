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

        cands = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            cur = temperatures[i]
            if len(cands) == 0:
                cands.append(i)
                continue
            else:
                cand = cands[-1]
                while temperatures[cand] < temperatures[i] and len(cands) > 0:
                    diff = abs(i - cand)
                    res[cand] = diff
                    cands.pop()
                    if len(cands) > 0:
                        cand = cands[-1]
                    else:
                        break
                cands.append(i)
        return res


        
