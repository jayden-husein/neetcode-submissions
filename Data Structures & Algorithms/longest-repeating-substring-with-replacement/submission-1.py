class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = defaultdict(int)
        best = 0
        i = 0
        for j in range(len(s)):
            freq[s[j]] += 1

            max_freq = max(freq.values())
            if ((j - i + 1) - max_freq) > k:
                freq[s[i]] -= 1
                i += 1


            best = max(best, j - i + 1 )

        return best