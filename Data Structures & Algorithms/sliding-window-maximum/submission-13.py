class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # idea: monotonic deque
        # if its out of the window, pop it out
        # keep max on left
        # while the top is less than num, pop top 
        # append to res if valid window 
        d = deque()
        res = []
        i = 0 
        for j in range(len(nums)):
            if d and d[0] < i: 
                d.popleft()
            while d and nums[d[-1]] < nums[j]: 
                d.pop()
            d.append(j)
            if j - i + 1 == k: 
                res.append(nums[d[0]])
                i += 1
        return res
              
