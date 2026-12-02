class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        left, right = 0, len(mat[0]) - 1

        while left <= right:
            mid = (left + right) // 2
            row = max(range(len(mat)), key=lambda r: mat[r][mid])

            if mid > 0 and mat[row][mid - 1] > mat[row][mid]:
                right = mid - 1
            elif mid < len(mat[0]) - 1 and mat[row][mid + 1] > mat[row][mid]:
                left = mid + 1
            else:
                return [row, mid]