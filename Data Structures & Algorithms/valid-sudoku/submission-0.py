class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows=set()
        columns=set()
        boxes=set()
        for i in range(9):
            for j in range(9):
                num=board[i][j]
                if num==".":
                    continue
                if (i,num) in rows:
                    return False
                if (j,num) in columns:
                    return False
                if (i//3,j//3,num ) in boxes:
                    return False
                rows.add((i,num))
                columns.add((j,num))
                boxes.add((i//3,j//3,num))
        return True

        