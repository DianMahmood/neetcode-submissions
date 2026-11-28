class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        firstR, lastR = 0, len(matrix) - 1

        while firstR <= lastR:
            middleR = (firstR + lastR) // 2
            if matrix[middleR][0] > target:
                lastR = middleR - 1
            elif matrix[middleR][-1] < target:
                firstR = middleR + 1
            else:
                break
        
        if not (firstR <= lastR):
            return False
        
        row = matrix[(firstR + lastR) // 2] # list of nums
        l, r = 0, len(row) - 1
        while l <= r:
            m = (l + r) // 2
            if row[m] < target:
                l = m + 1
            elif row[m] > target:
                r = m - 1
            else:
                return True
        return False