class Solution:
    def isPalindrome(self, s: str) -> bool:
        right = len(s) - 1
        left = 0;
        while left < right:
            if not (s[left].isalpha() or s[left].isdigit()) :
                left += 1
                continue

            if not (s[right].isalpha() or s[right].isdigit()):
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True