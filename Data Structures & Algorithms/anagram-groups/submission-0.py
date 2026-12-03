class Solution:
    # use the map with val list to group the strings
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = defaultdict(str)
        for val in strs:
            aha = ''.join(sorted(val))
            if aha not in group:
                group[aha] = []
            group[aha].append(val)
        result = []
        for key, val in group.items():
            result.append(val)
        return result
