# FILE: brain.py
# This is the upgraded "unbeatable" AI using the Minimax algorithm.

import math # We need this for 'infinity'

# --- Helper functions (from your original script) ---

def space_check(board, position):
    """Checks if a position on the board is free (' ')."""
    return board[position] == ' '

def full_board_check(board):
    """Checks if the board is full."""
    for i in range(1, 10):
        if space_check(board, i):
            return False
    return True

def win_check(board, choice):
    """Checks if the given 'choice' (marker) has won the game."""
    return ( 
           ( board[1] == choice and board[2] == choice and board[3] == choice )
        or ( board[4] == choice and board[5] == choice and board[6] == choice )
        or ( board[7] == choice and board[8] == choice and board[9] == choice )
        or ( board[1] == choice and board[4] == choice and board[7] == choice )
        or ( board[2] == choice and board[5] == choice and board[8] == choice )
        or ( board[3] == choice and board[6] == choice and board[9] == choice )
        or ( board[1] == choice and board[5] == choice and board[9] == choice )
        or ( board[3] == choice and board[5] == choice and board[7] == choice )  )

# --- The New Minimax AI ---

def get_available_moves(board):
    """Returns a list of all empty spots (1-9)."""
    return [i for i, spot in enumerate(board) if spot == ' ' and i != 0]

def minimax(board, depth, is_maximizing_player, ai_marker, player_marker):
    """
    The core recursive algorithm.
    - board: The current board state
    - depth: How many moves we are into the simulation
    - is_maximizing_player: True if it's the AI's turn, False for Player's
    - ai_marker: 'X' or 'O'
    - player_marker: 'X' or 'O'
    """
    
    # --- Base Cases (End of the game) ---
    if win_check(board, ai_marker):
        return 10 - depth  # AI wins. Prioritize winning sooner (higher score).
    if win_check(board, player_marker):
        return depth - 10  # Player wins. AI wants to avoid this (negative score).
    if full_board_check(board):
        return 0  # Draw

    # --- Recursive Steps ---
    
    if is_maximizing_player:
        # AI's turn (We want the HIGHEST score)
        best_score = -math.inf  # Initialize to negative infinity
        
        for move in get_available_moves(board):
            board[move] = ai_marker  # Try the move
            
            # Recurse: Call minimax for the *player's* turn (minimizing)
            score = minimax(board, depth + 1, False, ai_marker, player_marker)
            
            board[move] = ' '  # Undo the move (backtrack)
            best_score = max(best_score, score)  # Find the max score
            
        return best_score
        
    else:
        # Player's turn (We assume player plays optimally, so we want the LOWEST score)
        best_score = math.inf  # Initialize to positive infinity
        
        for move in get_available_moves(board):
            board[move] = player_marker  # Try the move
            
            # Recurse: Call minimax for the *AI's* turn (maximizing)
            score = minimax(board, depth + 1, True, ai_marker, player_marker)
            
            board[move] = ' '  # Undo the move (backtrack)
            best_score = min(best_score, score)  # Find the min score
            
        return best_score

def CompAI(board, name, ai_marker):
    """
    This is the main function called by main.py.
    It loops through all possible moves and picks the one
    with the best 'minimax' score.
    """
    
    best_score = -math.inf
    best_move = 0
    
    # Determine the player's marker
    player_marker = 'O' if ai_marker == 'X' else 'X'
    
    # Iterate through all empty spots on the board
    for move in get_available_moves(board):
        
        # 1. Try a move
        board[move] = ai_marker
        
        # 2. Get the score for this move by simulating the opponent's response
        # We set 'is_maximizing_player' to False because it's now the *opponent's* turn.
        move_score = minimax(board, 0, False, ai_marker, player_marker)
        
        # 3. Undo the move
        board[move] = ' '
        
        # 4. If this move's score is better than the current best_score, update it
        if move_score > best_score:
            best_score = move_score
            best_move = move
            
    return best_move