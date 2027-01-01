class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(len(board)):
            seen = set()
            for j in range(len(board[i])):
                if board[i][j] in seen and board[i][j] != '.':
                    print(111111111111, board[i][j], seen)
                    return False              
                seen.add(board[i][j])
            print(seen, '1')  
        
        for i in range(len(board)):
            seen = set()
            for j in range(len(board[i])):                        
                if board[j][i] in seen and board[j][i] != '.':
                    print(2222222222,i,j, board[i][j], seen)
                    return False
                seen.add(board[j][i])     
            print(seen, '2')  

        for i in range(0, len(board), 3):
            for j in range(0, len(board[i]), 3):
                seen = set()
                for o in range(i, i+3):
                    for k in range(j, j+3):
                        if board[o][k] in seen and board[o][k] != '.':
                            print(333333333333, board[o][k], seen)
                            return False
                        seen.add(board[o][k])
                print(seen)
        return True
