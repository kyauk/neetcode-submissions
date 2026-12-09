class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        List of str (strs)

        Goal: Group all anagrams into a sublists and return that total list

        Ex:

        Input: strs = ["act","pots","tops","cat","stop","hat"]
        Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]

        So when thinking anagrams, only thing matters is that the same characters are present, therefore
        we don't care about order

        because of that, we can just match each word to its anagram sublist by saying if it has the 
        same exact amount and type of letters, then it is an anagram, and add to list

        1. Look through each character and add it to a mapping
        2. Have a sublist for each specific mapping, and add it to it.
        """
        result = defaultdict(list)
        for word in strs:
            alpha = [0] * 26
            for ch in word:
                ch_embedding = ord(ch) - ord('a')
                alpha[ch_embedding] += 1
            result[tuple(alpha)].append(word)

        return list(result.values())

            





