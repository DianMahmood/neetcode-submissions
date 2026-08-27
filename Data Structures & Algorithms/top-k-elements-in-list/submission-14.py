class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = defaultdict(int)
        bucketList = [[] for i in range(len(nums) + 1)]

        for n in nums:
            freq[n] += 1

        for num, count in freq.items():
            bucketList[count].append(num)

        for i in range(len(bucketList) - 1, 0, -1):
            for num in bucketList[i]:
                res.append(num)
                if len(res) == k:
                    return res