class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # stack: if less than, add. if greater, pop top until its not greater than top.
        # each pop should calc the distance from the current to the top and put it in the right spot
        s = deque()
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while s and s[-1][0] < temp:
                old = s.pop()
                res[old[1]] = i - old[1]
            s.append((temp, i))
        return res
        