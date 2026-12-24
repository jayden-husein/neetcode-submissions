class Solution:
    def findMin(self, nums: List[int]) -> int:
        # since the array is rotated and sorted, it means it breaks off at a certain point 
        # dont need to do pivot
        # instead can just do midpoint and then check it against the left pointer
        # if its greater than left, that means its part of the 
        left, right = 0, len(nums) - 1
        res = float('inf')
        while left <= right: 
            mid = left + ((right - left) // 2)
            if nums[mid] >= nums[left]:
                res = min(res, nums[left])
                left = mid + 1
            else:
                right = mid - 1
                res = min(res, nums[mid])
        return res