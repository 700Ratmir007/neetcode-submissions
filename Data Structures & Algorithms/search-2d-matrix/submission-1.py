class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        l = 0
        r = m*n
        if matrix[m - 1][n - 1] < target:
            return False
        while r - l > 1:
            mid = (r + l) // 2
            i = mid // n
            j = mid % n
            if matrix[i][j] > target:
                r = mid
            else:
                l = mid
        i = l // n
        j = l % n
        if matrix[i][j] == target:
            return True
        return False