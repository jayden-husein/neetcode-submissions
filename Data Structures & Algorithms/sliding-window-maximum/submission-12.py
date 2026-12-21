class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # deque of current window, if left is outside of the valid window, pop it
        # seperate max variable? O(n) time O(n) space?
        # store index and only add to deque if smaller than max
        # if bigger, clear deque and add ? 
        d = deque()
        res = []
        i = 0
        for j in range(len(nums)):
            if d and d[0] < i: 
                d.popleft()
            
            while d and nums[j] >= nums[d[-1]]:
                d.pop()
            d.append(j)

            if j - i + 1 >= k: 
                res.append(nums[d[0]])
                i += 1
        
        return res