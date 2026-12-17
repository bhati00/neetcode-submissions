class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # find a window which have the max k + 1 unique chars 
        left, right = 0, 0
        pool = defaultdict(int)
        maxlen = 1
        maxchar, maxfreq = s[left], 1
        while right <= len(s) - 1: 

            pool[s[right]] += 1
            if pool[s[right]] > maxfreq:
                maxfreq, maxchar = pool[s[right]], s[right]

            while (right - left + 1) - maxfreq > k: # invalid window
                pool[s[left]] -= 1

                left += 1
            maxlen = max(right - left + 1, maxlen)

            right += 1
        return maxlen