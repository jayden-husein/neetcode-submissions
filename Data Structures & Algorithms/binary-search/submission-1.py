class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #
        i, j = 0, len(nums)
        for _ in range(len(nums)):
            index = ((j - i) // 2) + len(nums[0:i])
            num = nums[index]
            if num == target:
                return index
            elif num < target:
                i = index
            elif num > target:
                j = index
        return -1
