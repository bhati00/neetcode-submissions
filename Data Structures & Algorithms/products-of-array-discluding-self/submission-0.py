class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefixProduct = [1]*n
        suffixProduct = [1]*n
        left, right = 1, 1
        result = [0]*n
        for i in range(n):
            prefixProduct[i] = left
            left *= nums[i]
            suffixProduct[n-i-1] = right
            right *= nums[n-i-1]
        for i in range(n):
            result[i] = prefixProduct[i] * suffixProduct[i]
        return result
