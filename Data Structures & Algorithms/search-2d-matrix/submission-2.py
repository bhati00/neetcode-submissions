import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        temp = [num for row in matrix for num in row]
        idx = bisect.bisect_left(temp, target)
        if idx < len(temp) and temp[idx] == target:
            return True
        return False