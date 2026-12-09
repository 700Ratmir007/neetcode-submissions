class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        product = 1
        for i in range(1, len(output)):
            output[i] = product * nums[i - 1]
            product *= nums[i - 1]
        product = 1
        for j in range(-2, -len(nums) - 1, -1):
            output[j] *= product * nums[j + 1]
            product *= nums[j + 1]
        return output