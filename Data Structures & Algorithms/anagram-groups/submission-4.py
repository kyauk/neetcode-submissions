class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        alphabet = [0] * 26

        for word in strs:
            temp = [0] * 26
            for ch in word:
                temp[ord(ch) - ord('a')] += 1
            groups[tuple(temp)].append(word)

        return list(groups.values())
