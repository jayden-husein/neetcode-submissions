class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for n in range(len(nums)):
            i, j = n + 1, len(nums) - 1
            while i < j:
                total = nums[n] + nums[i] + nums[j]
                if total == 0:
                    res.add(tuple([nums[n], nums[i], nums[j]]))
                    j -= 1
                elif total < 0: 
                    i += 1
                else:
                    j -= 1
        return list(res)