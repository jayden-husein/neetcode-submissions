class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq = {}
        best = 0
        i = 0
        for j in range(len(s)):
            if s[j] in freq and freq[s[j]] >= i:
                i = freq[s[j]] +  1
            
            freq[s[j]] = j
            best = max(best, j - i + 1)

        return best