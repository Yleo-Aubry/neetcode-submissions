class Solution:
    def validPalindrome(self, s: str, count: int = 0) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if s[r] != s[l]:
                if count >= 1:
                    return False
                return self.validPalindrome(s[l+1:r+1], count + 1) or self.validPalindrome(s[l:r], count + 1)
            l += 1
            r -= 1
        return True
