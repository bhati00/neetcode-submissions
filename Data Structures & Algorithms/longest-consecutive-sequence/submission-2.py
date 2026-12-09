from collections import Counter
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans = 0
        freq = Counter(nums)
        seen = set()
        for key, val in freq.items():
            if key in seen:
                continue
            curr = 0
            # find ascending pair
            candidate = key
            while candidate in freq:
                seen.add(candidate)
                curr += 1
                candidate += 1
            # find descending pair
            candidate = key -1
            while candidate in freq:
                seen.add(candidate)
                curr += 1
                candidate -= 1
            ans = max(ans, curr)
        return ans