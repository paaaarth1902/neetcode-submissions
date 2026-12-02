class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        return self.rowValidity(board) and self.columnValidity(board) and self.gridValidity(board)

    def gridValidity(self, board):
        subGrids = collections.defaultdict(set)
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] in subGrids[(i // 3, j // 3)]:
                    return False
                else:
                    subGrids[(i // 3, j// 3)].add(board[i][j])
        return True


    def columnValidity(self, board):
        for i in range(9):
            numSet = set()
            for j in range(9):
                if board[j][i] != "." and board[j][i] in numSet:
                    return False
                elif board[j][i] == ".":
                    continue
                else:
                    numSet.add(board[j][i])
        
        return True

    def rowValidity(self, board):
        for i in range(9):
            numSet = set()
            for j in range(9):
                if board[i][j] != "." and board[i][j] in numSet:
                    return False
                elif board[i][j] == ".":
                    continue
                else:
                    numSet.add(board[i][j])
        
        return True


