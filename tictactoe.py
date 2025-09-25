"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    cross= 0
    oo=0
    for row in board:
        for p in row:
            if(p==X):
                cross+=1
            elif(p==O):
                oo+=1
    return X if cross==oo else O


def actions(board):
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] is None}



def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    
    if i < 0 or i > 2 or j < 0 or j > 2:
        raise Exception("Invalid move")
    if board[i][j] is not None:
        raise Exception("Cell already taken")
    if board[i][j] != EMPTY:
        raise Exception("Invalid action: cell is not empty.")
    
    # Use list comprehension for more efficient copying
    new_board = [row[:] for row in board]  # Shallow copy of each row
    new_board[i][j] = player(new_board)
    return new_board


def winner(board):
    """
    Returns the winner of the game (X or O), if there is one.
    Otherwise returns None.
    """

    # --- Horizontal check ---
    for row in range(len(board)):
        if board[row][0] is not None and all(board[row][col] == board[row][0] for col in range(len(board[row]))):
            return board[row][0]

    # --- Vertical check ---
    for col in range(len(board[0])):
        if board[0][col] is not None and all(board[row][col] == board[0][col] for row in range(len(board))):
            return board[0][col]

    # --- Diagonal check (top-left to bottom-right) ---
    if board[0][0] is not None and all(board[i][i] == board[0][0] for i in range(len(board))):
        return board[0][0]

    # --- Diagonal check (top-right to bottom-left) ---
    if board[0][len(board)-1] is not None and all(board[i][len(board)-1-i] == board[0][len(board)-1] for i in range(len(board))):
        return board[0][len(board)-1]

    # No winner
    return None
    


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if (winner(board)!=None):
        return True
    
    
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] is EMPTY :
                return False
    return True
                
    
            
def utility(board):
    win = winner(board)
    if win == X: return 1
    elif win == O: return -1
    else: return 0


def min_value(board):
    if terminal(board):
        return utility(board)
    v = float('inf')
    for move in actions(board):
        v = min(v, max_value(result(board, move)))
    return v
def max_value(board):
    if terminal(board):
        return utility(board)
    v = -float('inf')
    for move in actions(board):
        v = max(v, min_value(result(board, move)))
    return v
def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    possible_moves = actions(board)
    mi = None   
    if terminal(board) : return None
    if(player(board) == X):
        Best_score = -float('inf')
        for move in possible_moves:
            boardaftermove = result(board,move)
            score = min_value(boardaftermove)   # recursion call
            if score > Best_score:
                Best_score = score
                mi = move
        #try to increase score   
    else:  # player == O
        minscore = float('inf')
        for move in possible_moves:
            boardaftermove = result(board, move)
            score = max_value(boardaftermove)   # recursion call
            if score < minscore:
                minscore = score
                mi = move

        
    return mi
    
# def minimax(board):
#     if terminal(board):
#         return None

#     def max_value(board):
#         if terminal(board):
#             return utility(board), None
#         best_score = -float('inf')
#         best_move = None
#         for action in actions(board):
#             score, _ = min_value(result(board, action))
#             if score > best_score:
#                 best_score = score
#                 best_move = action
#         return best_score, best_move

#     def min_value(board):
#         if terminal(board):
#             return utility(board), None
#         best_score = float('inf')
#         best_move = None
#         for action in actions(board):
#             score, _ = max_value(result(board, action))
#             if score < best_score:
#                 best_score = score
#                 best_move = action
#         return best_score, best_move

#     current_player = player(board)
#     if current_player == "X":
#         _, move = max_value(board)
#     else:
#         _, move = min_value(board)

#     return move  # ONLY (i,j) tuple or None
