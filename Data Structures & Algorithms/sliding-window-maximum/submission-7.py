class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        d = deque()
        res = []
        i = 0
        for j in range(0, len(nums)):
            if d and d[0] <= j - k:
                d.popleft()
                
            while d and nums[d[-1]] <= nums[j]:
                d.pop()
                   
            d.append(j)
            if j - i == k - 1:
                res.append(nums[d[0]])
                i += 1

        return res
        
