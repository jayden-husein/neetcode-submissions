class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonic stack ?
        # store index and temp as a tuple in stack
        # (temp, index) 
        res = [0] * len(temperatures)
        s = []
        for i, temp in enumerate(temperatures):
            while s and temperatures[s[-1]] < temp: 
                old = s.pop()
                res[old] = i - old
            s.append(i)
        return res