class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonic stack ?
        # store index and temp as a tuple in stack
        # (temp, index) 
        res = [0] * len(temperatures)
        s = []
        for i, temp in enumerate(temperatures):
            while s and s[-1][0] < temp: 
                old = s.pop()
                res[old[1]] = i - old[1]
            s.append((temp, i))
        return res