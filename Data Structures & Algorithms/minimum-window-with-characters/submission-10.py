class Solution:
    def minWindow(self, s: str, t: str) -> str:
        count_t = defaultdict(int)
        for c in t: 
            count_t[c] += 1
        print(count_t)

        count_s = defaultdict(int)
        need = len(count_t)
        has = 0
        best = float("inf")
        best_start = 0
        i = 0
        for j in range(len(s)):
            count_s[s[j]] += 1
            if s[j] in count_t and count_s[s[j]] == count_t[s[j]]:
                has += 1
            
            while has == need: 
                if j - i + 1 < best: 
                    best = j - i + 1    
                    best_start = i 

                count_s[s[i]] -= 1
                if s[i] in count_t and count_s[s[i]] < count_t[s[i]]:
                    has -= 1
                i += 1
                
        if best == float('inf'): return ""
        return s[best_start:best_start + best]