class Solution:
    def findMin(self, nums: List[int]) -> int:
        m = nums[-1]
        l = 0
        r = len(nums)
        while l < r:
            mid = (l + r) // 2
            if nums[mid] <= m:
                r = mid
            else:
                l = mid + 1
        return nums[l]