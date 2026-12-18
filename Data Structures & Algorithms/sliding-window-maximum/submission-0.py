import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        windowheap = []
        right = 0
        result = []
        while right < len(nums):
            # removing stale element
            while windowheap and windowheap[0][1] <= right-k:
                heapq.heappop(windowheap)
            heapq.heappush(windowheap, (-nums[right], right))

            if right >= k-1:
                result.append(-windowheap[0][0])
            right += 1
        return result