def tic_tac_toe(board):
    n=len(board)
    for i in range(n):
        if board[i][0]==board[i][1]==board[i][2] and board[i][0]!='-':
            return f"Player {board[i][0]} wins"
        if board[0][i]==board[1][i]==board[2][i] and board[0][i]!='-':
            return f"Player {board[0][i]} wins"
    if board[0][0]==board[1][1]==board[2][2] and board[0][0]!='-':
        return f"Player {board[0][0]} wins"
    if board[0][2]==board[1][1]==board[2][0] and board[0][2]!='-':
        return f"Player {board[0][2]} wins"
    for row in board:
        if '-' in row:
            return "Game still ongoing"
    return "It's a draw"

board = [
        ['X', 'X', 'O'],
        ['-', 'O', 'X'],
        ['O', '-', 'X']
        ]

print("Tic-tac-toe Result: ", tic_tac_toe(board))
