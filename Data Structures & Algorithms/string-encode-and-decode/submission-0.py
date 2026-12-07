class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for val in strs:
            curr = len(val)
            result.append(str(curr)+ '#'+val)
        return ''.join(result)
    def decode(self, s: str) -> List[str]:
        result = []
        idx = 0
        while idx < len(s):
            start = idx
            while idx < len(s) and s[idx] != "#":
                idx += 1
            size = int(s[start:idx])
            substr = s[idx+1:idx+size+1]
            result.append(substr)
            idx += (size+1)

        return result
