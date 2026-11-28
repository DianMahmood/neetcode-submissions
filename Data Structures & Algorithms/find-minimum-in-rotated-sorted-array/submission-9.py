class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            
            m = (l + r) // 2
            if nums[m] < nums[r]:
                res = min(nums[m], res)
                r = m - 1
            elif nums[m] >= nums[r]:
                res = min(nums[l], res)
                l = m + 1
        
        return res