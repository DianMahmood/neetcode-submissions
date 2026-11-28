class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        l, r = 0, (rows * cols) - 1

        while l <= r:
            m = (l + r) // 2
            value = matrix[m // cols][m % cols]
            if value > target:
                r = m - 1
            elif value < target:
                l = m + 1
            else:
                return True
        
        return False