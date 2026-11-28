class Solution:
    def findMin(self, nums: List[int]) -> int:
        currMin = nums[0]
        l, r = 0, len(nums) - 1

        if nums[l] <= nums[r]:
            return currMin
        
        while l <= r:
            m = (l + r) // 2
            if nums[m] >= nums[l]:
                currMin = min(currMin, nums[l])
                l = m + 1
            else:
                currMin = min(currMin, nums[m])
                r = m - 1

        return currMin    