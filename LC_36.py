class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row = defaultdict(set)
        col = defaultdict(set)
        box = defaultdict(set)

        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    continue

                # A group consist of 3 rows and 3 cols
                # A group is in terms of a box
                box_row = r // 3
                box_col = c // 3
                box_key = (box_row, box_col)

                if digit in row[r]:
                    return False
                if digit in col[c]:
                    return False
                if digit in box[box_key]:
                    return False

                # pass
                row[r].add(digit)
                col[c].add(digit)
                box[box_key].add(digit)
        return True


