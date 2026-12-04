class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0
        for n in num_set:
            if n - 1 in num_set:
                continue
            seq = []
            i = n
            while i in num_set:
                seq.append(i)
                i += 1
            print(seq)
            best = max(best, len(seq))

        return best 
