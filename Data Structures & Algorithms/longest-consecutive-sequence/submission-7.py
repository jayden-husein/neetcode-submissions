class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0
        for i, n in enumerate(nums):
            if (n - 1) in num_set: 
                continue
            curr = 1
            while (n + 1) in num_set:
                curr += 1
                n += 1
            best = max(best, curr)
        return best

