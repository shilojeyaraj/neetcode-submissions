class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        right = len(matrix[0]) - 1
        row = 0
        while row <= len(matrix) - 1:
            if target > matrix[row][right]:
                row += 1
                continue
            left = 0
            right = len(matrix[0]) - 1
            while left <= right:
                mid = (left + right) // 2
                if matrix[row][mid] > target:
                    right = mid - 1
                elif matrix[row][mid] < target:
                    left = mid + 1
                else:
                    return True
            return False
        return False
