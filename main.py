GRID_SIZE = 5

player = [0, 0]
r,c = player
walls = {(1, 1), (1, 2), (3, 1), (2, 3)}
coins = {(0, 2), (2, 1), (4, 4)}
goal = (4, 4)

print("Start:", player)
print("Coins to collect:", len(coins))
print("Goal:", goal)

def draw_board():
  for r in range (GRID_SIZE):
    rowDisplay = []
    for c in range (GRID_SIZE):
      if [r,c] == player:
        rowDisplay.append("P")
      elif (r,c) in walls:
        rowDisplay.append("#")
      elif (r,c) in coins:
        rowDisplay.append("C")
      elif (r,c) == goal:
        rowDisplay.append("G")
      else:
        rowDisplay.append(".")
    print(" ".join(rowDisplay))

def move_player(direction):
    global player, r, c,coinsCollected
    oldr, oldc = r, c

    while direction not in ("W", "A", "S", "D"):
        print("Please use W, A, S, or D")
        direction = input("Move (W/A/S/D): ").strip().upper()

    if direction == "W":
        r -= 1
    elif direction == "S":
        r += 1
    elif direction == "A":
        c -= 1
    elif direction == "D":
        c += 1
    if r < 0 or r >= GRID_SIZE or c < 0 or c >= GRID_SIZE:
      print("Cannot go out of the grid.")
      r,c = oldr, oldc
      return False
    if (r,c) in walls:
      print("Cannot go into walls")
      r,c = oldr, oldc
      return False
      
    player[0],player[1] = r,c
  
    if (r, c) in coins:
      coins.remove((r, c))
      coinsCollected += 1
      print("Collected a coin! Collected:", coinsCollected, "| Remaining:", len(coins))

    if tuple(player) == goal:
        if len(coins) == 0:
            print("You collected all the coins and reached the goal! Victory!")
        else:
            print("You reached the goal, but you still have", len(coins) , "coins left to collect.")
    return True

#Main Program

coinsCollected = 0
won = False

while won == False:
  draw_board()
  print("Coins collected:", coinsCollected, "| Coins left:", len(coins))
  valid_move = False
  while valid_move == False:
    direction = input("Move (W/A/S/D): ").strip().upper()
    valid_move = move_player(direction)

    if (r,c) == goal and len(coins) == 0:
        won = True

draw_board()
print("Final coins collected:", coinsCollected)
