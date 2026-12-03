class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_map = defaultdict(int)
        for c in t: 
            t_map[c] += 1

        window = defaultdict(int)
        res = ""
        has = 0
        i = 0
        for j in range(len(s)):
            if s[j] in t_map:
                window[s[j]] += 1
                if window[s[j]] <= t_map[s[j]]:
                    has += 1
                
            while has == len(t):
                if not res or j - i + 1 < len(res):
                    res = s[i:j + 1] 
                window[s[i]] -= 1
                if s[i] in t_map and window[s[i]] < t_map[s[i]]:
                    has -= 1
                i += 1

        return res
            
        