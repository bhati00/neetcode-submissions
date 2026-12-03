from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map1 = Counter(list(s))
        map2 = Counter(list(t))
        if map1 == map2:
            return True
        return False