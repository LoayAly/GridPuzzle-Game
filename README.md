# Grid-Puzzle-Game
A command-line puzzle game written in Python where you navigate a 5x5 grid, pick up coins, avoid walls and out-of-bounds moves, and reach the goal.

How It Works
Board Display (draw_board): Loops over the 5x5 grid row by row and prints P for the player, # for walls, C for coins, G for the goal, and . for open tiles.

Movement & Checks (move_player): Accepts W, A, S, or D (re-prompting on invalid keys), checks that the target tile is inside the grid and not in walls, restores the previous position if blocked, updates coin counts when landing on a coin, and checks whether the goal has been reached.

Game Loop: Draws the board, shows how many coins you have collected and how many remain, loops until a valid move is entered, and ends once you reach the goal with zero coins left.

Controls & Symbols
Controls: W (up), A (left), S (down), D (right). Invalid keys ask again; hitting a wall or grid edge cancels that move and lets you retry.

Win Condition: Reach G after collecting every C on the board.

Symbols:

P: Player

#: Wall

C: Coin

G: Goal

.: Empty space
