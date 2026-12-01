class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False

        origin = x
        rev = 0

        while x > 0:
            last = x % 10
            rev = rev * 10 + last
            x = x // 10
        
        return origin == rev

        