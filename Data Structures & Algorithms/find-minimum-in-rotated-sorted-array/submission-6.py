class Solution:
    def findMin(self, nums: List[int]) -> int:
        currMin = nums[0]
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] > nums [l]:
                currMin = (nums[l] if nums[l] < currMin else currMin)
                l = m + 1
            elif nums[m] < nums[r]:
                currMin = (nums[m] if nums[m] < currMin else currMin)
                r = m - 1
            else:
                currMin = (nums[m] if nums[m] < currMin else currMin)
                l = m + 1

        return currMin            