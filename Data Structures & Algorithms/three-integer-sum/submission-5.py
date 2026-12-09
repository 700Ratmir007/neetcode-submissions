class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = set()
        for i in range(len(nums) - 2):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                res = nums[j] + nums[k]
                if res == -nums[i]:
                    output.add((nums[i],nums[j],nums[k]))
                    j += 1
                    k -= 1
                if res < -nums[i]:
                    j += 1
                if res > -nums[i]:
                    k -= 1
        return [list(x) for x in output]

