class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right: 
            print("og: " + s[left] + " " + s[right])
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            
            print("after check: " + s[left] + " " + s[right])
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True

    