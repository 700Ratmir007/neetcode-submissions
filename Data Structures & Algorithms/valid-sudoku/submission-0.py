class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        a = [set() for _ in range(9)]
        b = [set() for _ in range(9)]
        c = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if int(board[i][j]) in a[i]:
                    return False
                if int(board[i][j]) in b[j]:
                    return False
                a[i].add(int(board[i][j]))
                b[j].add(int(board[i][j]))
                if i >= 0 and i <= 2:
                    if int(board[i][j]) in c[(j + 3) // 3 - 1]:
                        return False
                    c[(j + 3) // 3 - 1].add(int(board[i][j]))
                if i >= 3 and i <= 5:
                    if int(board[i][j]) in c[3 + (j + 3) // 3 - 1]:
                        return False
                    c[3 + (j + 3) // 3 - 1].add(int(board[i][j]))
                if i >= 6 and i <= 8:
                    if int(board[i][j]) in c[6 + (j + 3) // 3 - 1]:
                        return False
                    c[6 + (j + 3) // 3 - 1].add(int(board[i][j]))
        return True

