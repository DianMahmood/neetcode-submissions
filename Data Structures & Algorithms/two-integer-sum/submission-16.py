class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashNums = {} # val : index

        for i, n in enumerate(nums):
            diff = target - n

            if diff in hashNums and hashNums[diff] != i:
                return [hashNums[diff], i]
            
            hashNums[n] = i