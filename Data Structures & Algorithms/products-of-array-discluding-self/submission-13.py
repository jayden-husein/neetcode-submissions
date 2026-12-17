class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        for i in range(1, len(nums)):
            res[i] = nums[i - 1] * res[i - 1]
        post = 1
        for i in range(len(nums) - 1, 0, -1):
            post *= nums[i]
            res[i - 1] *= post
        
        return res