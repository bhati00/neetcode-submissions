import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        heap = []
        for key, val in count.items():
            heapq.heappush(heap, (-val, key))
        top_counts = []
        for _ in range(min(k, len(heap))):
            neg_count, ui = heapq.heappop(heap)
            top_counts.append(ui);
        return top_counts

