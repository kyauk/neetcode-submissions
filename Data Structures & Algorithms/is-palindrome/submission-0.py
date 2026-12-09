class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Given a string, return if it is a palindrome or not 
        """

        s = "".join(ch.lower() for ch in s if ch.isalnum())
        start = 0
        end = len(s) - 1
        mid = len(s) // 2
        start_arr = s[start:mid]
        if len(s) % 2 == 0:
            end_arr = s[mid:]
        else:
            end_arr = s[mid+1:]
        i = 0
        while i < len(start_arr):
            if start_arr[i] != end_arr[len(end_arr) - 1 - i]:
                print(start_arr[i])
                print(end_arr[len(end_arr) - 1 - i])
                return False
            i+=1
        return True
