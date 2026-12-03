class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = defaultdict(int)
        i = 0
        best = 0
        for j in range(len(s)):
            if s[j] in chars and chars[s[j]] >= i: 
                i = chars[s[j]] + 1
                
            chars[s[j]] = j
            j += 1
            best = max(best, j - i)
        return best