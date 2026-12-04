class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = "".join(c.lower() for c in s if c.isalnum())
        l = 0
        r = len(s1) - 1
        while r >= l:
            if s1[r] != s1[l]:
                return False
            else:
                l += 1
                r -= 1
        
        return True
