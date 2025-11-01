# FILE: main.py

import eel
import brain  # Your NEW brain.py file
import logging

def convert_js_board_to_py_list(js_board):
    """
    Converts the JavaScript board object {1: ' ', 2: 'X', ...}
    into the Python list [' ', ' ', 'X', ...]
    """
    py_board = [' '] * 10
    for i in range(1, 10):
        key = str(i) # JS keys are strings
        if key in js_board:
            py_board[i] = js_board[key]
    return py_board

# 'web' is the folder where your index.html is
eel.init('web')

@eel.expose  
def get_ai_move(js_board, ai_marker):
    """
    This function will be called by JavaScript.
    It gets the board, calls the AI brain, and returns the move.
    """
    
    py_board_list = convert_js_board_to_py_list(js_board)
    
    logging.info(f"AI Move Requested: Marker={ai_marker}, Board={py_board_list}")

    # --- This now calls your original CompAI function ---
    # The 'name' parameter ("Computer") is just a placeholder
    position = brain.CompAI(py_board_list, "Computer", ai_marker)

    logging.info(f"AI 'brain.py' calculated move: {position}")

    return position

print("Starting Eel app... Press CTRL+C to quit.")
eel.start('index.html', size=(500, 700))