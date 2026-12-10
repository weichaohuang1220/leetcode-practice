from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        """
        rows：1:set(1,2,3,4...)
        cols  1:set(1,2,3,4...)
        boxes ((0,0):set(1,2,3,4...))

        """
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        row = len(board)
        col = len(board[0])
        for r in range(row):
            for c in range(col):

                if board[r][c] == ".":
                    continue

                box_r = r // 3
                box_c = c // 3
                boxes_axis = (box_r, box_c)

                if board[r][c] in rows[r]:
                    return False
                if board[r][c] in cols[c]:
                    return False
                if board[r][c] in boxes[boxes_axis]:
                    return False

                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                boxes[boxes_axis].add(board[r][c])
        return True







