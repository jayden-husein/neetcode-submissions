class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        best = 0
        i = 0
        for j in range(len(s)):
            while s[j] in seen and seen[s[j]] >= i:
                i = seen[s[j]] + 1
            seen[s[j]] = j
            best = max(best, j - i + 1)
        return best