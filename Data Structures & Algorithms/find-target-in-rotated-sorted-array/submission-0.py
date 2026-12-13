class Solution:
    def search(self, nums: List[int], target: int) -> int:
        m = nums[-1]
        l = 0
        r = len(nums)
        while l < r:
            mid = (l + r) // 2
            if nums[mid] <= m:
                r = mid
            else:
                l = mid + 1
        if target > nums[-1]:
            lo = 0
            hi = l
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] >= target:
                    hi = mid
                else:
                    lo = mid + 1
            if lo < l and nums[lo] == target:
                return lo
            return -1
        else:
            lo = l
            hi = len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] >= target:
                    hi = mid
                else:
                    lo = mid + 1
            if lo < len(nums) and nums[lo] == target:
                return lo
            return -1