class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        res = 0
        for n in num_set: 
            if n - 1 in num_set:
                continue 
            seq = [n]
            i = n
            while i + 1 in num_set:
                i += 1
                seq.append(i)
            res = max(res, len(seq))

        return res