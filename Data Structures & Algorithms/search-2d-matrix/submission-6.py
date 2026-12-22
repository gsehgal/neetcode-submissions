class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        brow = len(matrix)-1
        trow = 0
        found = False
        rCol = len(matrix[0])-1
        midRow=0
        while trow<=brow:
            midRow = (trow + brow)//2
            if target>= matrix[midRow][0] and target <= matrix[midRow][rCol]:
                found=True
                break
            elif target < matrix[midRow][0]:
                brow = midRow-1
            else:
                trow = midRow+1
        if not found:
            return False
        lcol=0
        while lcol<=rCol:
            midCol = (lcol+rCol)//2
            if target==matrix[midRow][midCol]:
                return True
            if target>matrix[midRow][midCol]:
                lcol=midCol+1
            else:
                rCol=midCol-1
        return False


        