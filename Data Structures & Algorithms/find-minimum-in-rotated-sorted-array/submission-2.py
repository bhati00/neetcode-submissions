class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return nums[0] if nums[0] < nums[1] else nums[1]
        left, right = 0, len(nums)-1
        while left < right:
            mid = (right + left)//2
            if nums[mid-1]> nums[mid] < nums[mid+1]:
                return nums[mid]
            elif nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1
        return nums[left]