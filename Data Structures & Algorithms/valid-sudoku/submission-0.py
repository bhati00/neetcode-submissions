class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def isValid(i, j):
            # check col
            for l in range(9):
                if board[i][l] == board[i][j] and j != l:
                    print(board[i][l],i,j)
                    return False
            # check row
            for l in range(9):
                if board[l][j] == board[i][j] and i != l:
                    print(board[l][j],i,j)
                    return False 
            # check the box
            rstart, cstart = (i//3)*3, (j//3)*3
            for u in range(3):
                for l in range(3):
                    if board[rstart+u][cstart+l] == board[i][j] and (i!=rstart+u and j!=cstart+l):
                        return False
            return True
        for i in range(9):
            for j in range(9):
                if board[i][j] != '.' and isValid(i,j) == False:
                    return False
        return True
