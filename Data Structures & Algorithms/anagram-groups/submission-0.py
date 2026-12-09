class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Given array of strings, we want to group all anagrams together into a sublist

        Anagram: string that conatins exact same characters as another string, but order can differ
        

        So all we really care about is that they have to have the same amount of characters present

        We set a mapping of the alphabet, with each letter being a key
        To make it more legible and to avoid unnecessary computation, just have alphabet
        be ordinal data where index 0 is a, index 25 is z. (26 total entries)

        Then we are going to look at each character in the str, and map its letter to the alphabet map


        """

        result = defaultdict(list)
        for s in strs:
            alpha = [0]*26
            for letter in s:
                # this allows for the ascii value to be a range from [0,25]
                letter_embedded = ord(letter) - ord('a')
                alpha[letter_embedded] += 1
            # append this mapping to result dictionary
            result[tuple(alpha)].append(s)
        return list(result.values())


            





