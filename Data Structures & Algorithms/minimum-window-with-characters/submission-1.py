from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        freq = Counter(t)
        window = defaultdict(int)
        minsize, ans = float('inf'), ""
        right, left = 0, 0
        have, need = 0, len(freq)

        # def contains(freq1, freq2):
        #     for key, val in freq1.items():
        #         if key in freq2 and val <= freq2[key]:
        #             continue
        #         else:
        #             return False
        #     return True

        while right < len(s):
            window[s[right]] += 1
            if s[right] in freq and freq[s[right]] == window[s[right]]:
                have += 1
            while left <= right and have == need:
                if minsize >= right - left + 1:
                    minsize = right - left + 1
                    ans = s[left:right+1]
                if s[left] in freq and freq[s[left]] == window[s[left]]:
                    have -= 1
                window[s[left]] -= 1
                left += 1

            right += 1
        return ans      




