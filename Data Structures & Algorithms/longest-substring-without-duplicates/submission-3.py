class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pool = set()
        left, right = 0, 0
        maxlen = 0
        while right <= len(s)-1:
            while left <= right and s[right] in pool:
                pool.remove(s[left])
                left += 1
            pool.add(s[right])
            maxlen = max(maxlen, right - left + 1)
            right += 1
        return maxlen


