class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        template = {}
        for ch in s:
            if ch in template:
                template[ch] += 1
            else:
                template[ch] = 1
        for ch in t:
            if ch not in template:
                return False
            template[ch] -= 1
            if template[ch] < 0:
                return False
            if template[ch] == 0:
                del template[ch]
        print(template, len(template))
        if len(template) != 0:
            return False
        return True
