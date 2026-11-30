class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        seen = {s[0]: 0}
        best = 1
        i, j = 0, 1
        while j < len(s):
            if s[j] in seen and seen[s[j]] >= i:
                i = seen[s[j]] + 1
                
            best = max(best, len(s[i:j + 1]))
            seen[s[j]] = j
            j += 1

        return best