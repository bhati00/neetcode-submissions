from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq = Counter(s1)
        window = Counter(s2[:len(s1)])
        right = len(s1)
        while right < len(s2):
            if window == freq:
                return True
            window[s2[right]] += 1
            window[s2[right-len(s1)]] -= 1
            if window[s2[right-len(s1)]] == 0:
                del window[s2[right-len(s1)]]
            right += 1
        if window == freq:
            return True
        return False
        