class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums) + 1)]
        freq = defaultdict(int)
        for num in nums: 
            freq[num] += 1
        for num, count in freq.items():
            counts[count].append(num)
        res = []
        for _ in range(k):
            i = len(counts) - 1
            while not counts[i]:
                i -= 1
            res.append(counts[i].pop())

        return res