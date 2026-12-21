class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        half = (len(nums1)+len(nums2)) // 2
        left, right = 0, len(nums1)-1
        while True:
            mid1 = (left+right)//2
            mid2 = half - mid1 - 2 # mid1 
            left1 = float('-inf') if mid1 < 0 else nums1[mid1]
            right1 = float('inf') if mid1 + 1 >= len(nums1) else nums1[mid1+1]
            left2 = float('-inf') if mid2 < 0 else nums2[mid2]
            right2 = float('inf') if mid2 + 1 >= len(nums2) else nums2[mid2+1]

            if max(left1, left2) <= min(right1, right2):
                if (len(nums1) + len(nums2)) % 2 == 0:
                    return (max(left1, left2)+min(right1, right2)) / 2
                return min(right1, right2)
            if left1 > right2:
                right = mid1 - 1
            else:
                left = mid1 + 1