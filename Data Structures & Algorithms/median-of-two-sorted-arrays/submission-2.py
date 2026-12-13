class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n = len(nums1)
        m = len(nums2)
        k = (n + m) // 2
        l = max(0, k - m)
        r = min(n, k)
        while l < r:
            mid = (l + r) // 2
            nums1_left = nums1[mid - 1] if mid > 0 else float("-inf")
            nums2_left = nums2[k - mid - 1] if k - mid > 0 else float("-inf")
            nums1_right = nums1[mid] if mid < n else float("inf")
            nums2_right = nums2[k - mid] if k - mid < m else float("inf")
            if nums2_left <= nums1_right:
                r = mid
            else:
                l = mid + 1
        nums1_left = nums1[l - 1] if l > 0 else float("-inf")
        nums2_left = nums2[k - l - 1] if k - l > 0 else float("-inf")
        nums1_right = nums1[l] if l < n else float("inf")
        nums2_right = nums2[k - l] if k - l < m else float("inf")
        if (n + m) % 2 == 1:
            return min(nums1_right, nums2_right)
        return (min(nums1_right, nums2_right) + max(nums1_left, nums2_left)) / 2

