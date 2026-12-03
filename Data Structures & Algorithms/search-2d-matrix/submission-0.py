class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        cols = len(matrix[0])
        left, right = 0, len(matrix) * cols - 1

        while left <= right:
            mid = (left + right) >> 1
            r, c = divmod(mid, cols)
            val = matrix[r][c]

            if val == target:
                return True
            elif val < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False
        