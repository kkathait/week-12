import numpy as np
from IPython.display import clear_output
import time
import seaborn as sns
import matplotlib.pyplot as plt


def update_board(current_board):
    # your code here ...

    # Get the dimensions of the board
    rows, cols = current_board.shape

    # Create a new board filled with zeros
    updated_board = np.zeros(current_board.shape, dtype=int)

    # Loop through every cell
    for i in range(rows):
        for j in range(cols):

            # Count the living neighbors
            neighbors = 0

            # Check all 8 surrounding positions
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    # Skip the current cell
                    if di == 0 and dj == 0:
                        continue

                    # Calculate the neighbor's position
                    ni = i + di
                    nj = j + dj

                    # Make sure the neighbor is inside the board
                    if 0 <= ni < rows and 0 <= nj < cols:
                        neighbors += current_board[ni, nj]

            # Apply the Game of Life rules
            if current_board[i, j] == 1:

                # Living cells survive with 2 or 3 neighbors
                if neighbors == 2 or neighbors == 3:
                    updated_board[i, j] = 1

                # Otherwise, they die
                else:
                    updated_board[i, j] = 0

            else:

                # Dead cells become alive with exactly 3 neighbors
                if neighbors == 3:
                    updated_board[i, j] = 1

    # Return the updated board
    return updated_board


def show_game(game_board, n_steps=10, pause=0.5):
    """
    Show `n_steps` of Conway's Game of Life, given the `update_board` function.

    Parameters
    ----------
    game_board : numpy.ndarray
        A binary array representing the initial starting conditions for Conway's Game of Life. In this array, ` represents a "living" cell and 0 represents a "dead" cell.
    n_steps : int, optional
        Number of game steps to run through, by default 10
    pause : float, optional
        Number of seconds to wait between steps, by default 0.5
    """
    for step in range(n_steps):
        clear_output(wait=True)

        # update board
        game_board = update_board(game_board)

        # show board
        sns.heatmap(game_board, cmap='tab20c_r', 
                    cbar=False, square=True, linewidths=1)
        plt.title(f'Board State at Step {step + 1}')
        plt.show()

        # wait for the next step
        if step + 1 < n_steps:
            time.sleep(pause)
                    