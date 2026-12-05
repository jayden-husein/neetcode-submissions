class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = defaultdict(int)
        for c in t:
            t_count[c] += 1

        res = ""
        has = 0

        i = 0
        for j in range(len(s)):
            if s[j] in t_count:
                t_count[s[j]] -= 1
                if t_count[s[j]] == 0:
                    has += 1
            
            while has == len(t_count):
                if not res or j - i + 1 < len(res):
                    res = s[i:j + 1]
                if s[i] in t_count:
                    t_count[s[i]] += 1
                    if t_count[s[i]] > 0:
                        has -= 1
                i += 1
                
        
        return res
            

            