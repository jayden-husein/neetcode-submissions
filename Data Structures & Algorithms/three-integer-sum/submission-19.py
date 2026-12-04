class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for n in range(len(nums)):
            if n > 0 and nums[n] == nums[n - 1]: continue
            i, j = n + 1, len(nums) - 1
            while i < j:
                total = nums[n] + nums[i] + nums[j]
                if total == 0:
                    res.append([nums[n], nums[i], nums[j]])
                    j -= 1
                    while i < j and nums[j] == nums[j + 1]:
                        j -= 1
                elif total < 0: 
                    i += 1
                else:
                    j -= 1
        return res