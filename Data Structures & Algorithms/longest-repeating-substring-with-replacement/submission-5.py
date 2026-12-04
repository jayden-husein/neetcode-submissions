class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        i = 0
        best = 0
        for j in range(len(s)):
            freq[s[j]] += 1
            if len(s[i:j + 1]) - max(freq.values()) <= k:
                best = max(best, j - i + 1)
            else:
                while len(s[i:j + 1]) - max(freq.values()) > k:
                    freq[s[i]] -= 1
                    i += 1
                    

        return best