import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row, col = len(matrix), len(matrix[0])
        low, high = 0, row
        while low < high:
            mid = (low+high)// 2
            if matrix[mid][0] <= target:
                low = mid + 1
            else:
                high = mid
                
        idx = bisect.bisect_left(matrix[low-1], target)
        print(mid, idx)
        if idx < col and matrix[low-1][idx] == target:
            return True
        return False