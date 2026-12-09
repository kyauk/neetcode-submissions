class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        order doesn't matter, but which words are there matter
        therefore we can simply just id those words, and if that same pattern is shown later
        just group those together

        For each striing
        Log each letter into a dictionary
        log that dictionary into a main dictionary

        result is the values of such dictionary
        
        
        """
        
        res = defaultdict(list)
        for s in strs:
            word_embedding = [0] * 26
            for c in s:
                letter_embedding = ord(c) - ord('a')
                word_embedding[letter_embedding] += 1
            res[tuple(word_embedding)].append(s)

        return list(res.values())
