class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # if has == need: valid substring and compare to best and move i after

        count_t = Counter(t)
        
        count_s = defaultdict(int)
        best = float('inf')
        has = 0
        need = len(count_t)
        best_start = i = 0
        for j in range(len(s)):
            count_s[s[j]] += 1
            if s[j] in count_t and count_s[s[j]] == count_t[s[j]]:
                has += 1
            
            while has == need: 
                if j - i + 1 < best: 
                    best_start = i 
                    best = j - i + 1
                count_s[s[i]] -= 1
                if s[i] in count_t and count_s[s[i]] < count_t[s[i]]:
                    has -= 1
                i += 1
        
        if best == float('inf'): return ""
        else: return s[best_start: best_start + best]
                
            