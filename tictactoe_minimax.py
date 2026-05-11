# import pygame library
import pygame
from pygame.locals import *

# Initialize pygame
pygame.init()

# Constants
X_VAL = 1
O_VAL = -1
X_COLOR = (255, 0, 0)
O_COLOR = (0, 200 , 0)
O_RADIUS = 60


# Variables for UI drawing
board_width = 600
board_height = 600
cell_width = board_width // 3
cell_height = board_height // 3
cell_boundary = 30
line_width = 5

# Global variables to maintain the game state
data = []
clicked = False
cell_value = X_VAL
winner = ""
game_finished = False


# Initialize font
font = pygame.font.SysFont(None, 40)
# Initialize window title
pygame.display.set_caption("Tic-tac-toe")
# Set screen size
screen = pygame.display.set_mode((board_width, board_height))


# Game UI Logic
def draw_grid():
    bg = (255,200,200) # background color
    line_color = (50, 50, 50) # line color

    screen.fill(bg)
    # We draw the grid by drawing 3 vertical and 3 horizontal lines separated by fixed intervals
    for i in range(1,3):
        # Draw horizontal line
        pygame.draw.line(screen, line_color, (0, i*200), (board_width, i*200), line_width)
        # Draw vertical line
        pygame.draw.line(screen, line_color, (i*200, 0), (i*200, board_height), line_width)

# get cell based on coordinates of location where user clicked
# input (x,y) : coordinates on screen where user clicked
# output : tuple representing cell (0-2, 0-2)
def get_cell(x,y):
    return (x//cell_width, y//cell_height)
        
# Helper function to draw the letter X on the screen when user makes move
# input :  cell represented by tuple (0-2, 0-2)
def draw_X(x, y):
    # Coordinate of the cell is calculated by multiplying the x and y values of cell by width and height of each cell respectively
    # Letter X is drawn by drawing to diagonally intersecting lines
    pygame.draw.line(screen, X_COLOR, (x * cell_width + cell_boundary, y * cell_height + cell_boundary), (x * cell_width + (cell_width - cell_boundary), y * cell_height + (cell_height - cell_boundary)), line_width )
    pygame.draw.line(screen, X_COLOR, (x * cell_width + cell_boundary, y * cell_height + (cell_height - cell_boundary)), (x * cell_width + (cell_width - cell_boundary), y * cell_height + cell_boundary), line_width )

# Helper function to draw the letter O on the screen when AI makes the move
def draw_O(x, y):
    pygame.draw.circle(screen, O_COLOR, (x * cell_width + cell_width/2, y * cell_height + cell_height/2), O_RADIUS, 10 )

# Helper function to show winner on UI
# input : "Player 1" ,"Player 2" or "Draw"
def show_winner(winner):
    textimg = font.render("Winner : " + winner, True, (0,0,255)) 
    screen.blit(textimg, (board_width//2 - 100, board_height//2 - 50))
    
# render the X and Y values on board based on state of data 
def update_board(data):
    x = 0
    # Iterate through all the rows and cols in the list data
    for row in data:
        y = 0
        for cell in row:
            # If value in cell is 1, draw X in the cell using helper function
            if cell == X_VAL:
                draw_X(x,y)
            # If value in cell is -1, draw O in the cell using helper function
            if cell == O_VAL:
                draw_O(x,y)
            y += 1
        x += 1
        # We keep the cell blank for value 0 in the list location.


# Game Model

# Clear the board by setting all cells to O
def init_data():
    global data
    data = []
    # Create an empty 2D data grid [[0,0,0], [0,0,0], [0,0,0]]
    for i in range(3):
        data.append([0] * 3)

# Reset the board including game state
def reset_data():
    # Make sure we update the global variables
    global data
    global game_finished
    global winner
    global cell_value
    init_data()
    # Reset the game status
    game_finished = False
    # Reset the winner
    winner = ""
    # Reset the turn to X i.e. Player 1
    cell_value = X_VAL

# Helper function to check if a cell is empty
def is_cell_empty(cell):
    return data[cell[0]][cell[1]] == 0

# Helper function to update the list using cell and value to be set
def update_data(cell, cell_value):
    if data[cell[0]][cell[1]] == 0:
        data[cell[0]][cell[1]] = cell_value

# Function containing logic to check the result based on state of the board
# returns a tuple (board_full -> True/False, result : 0 [draw], 1 [Player 1/ X], -1 [Player 2/ O])
def check_result(data):
    res = 0
    # check rows
    for row in data:
        if sum(row) == 3:
            res = 1
        if sum(row) == -3:
            res = -1
    # check cols
    for i in range(3):
        if data[0][i] + data[1][i] + data[2][i] == 3:
            res = 1
        if data[0][i] + data[1][i] + data[2][i] == -3:
            res = -1
    # check diagonals
    if data[0][0] + data[1][1] + data[2][2] == 3: # all 3 cells are X i.e 1
        res = 1
    if data[0][0] + data[1][1] + data[2][2] == -3: # all 3 cells are O i.e -1
        res = -1
    if data[0][2] + data[1][1] + data[2][0] == 3: # all 3 cells are X i.e 1
        res = 1
    if data[0][2] + data[1][1] + data[2][0] == -3: # # all 3 cells are O i.e -1
        res = -1
    
    # If all cells in data are non-zero values (-1 or 1) then the board is full
    board_full = True
    for row in data:
        for cell in row:
            if cell == 0:
                board_full = False
                break

    return (board_full, res)
    

# Set winner global variable and mark the game as finished
def set_winner(player):
    global winner
    global game_finished
    winner = player
    game_finished = True 

# Sets the winner and game status by calling the set_winner method
def process_result(board_full, res):
    if res == 1:
        set_winner("Player 1")
        return True
    elif res == -1:
        set_winner("Player 2")
        return True
    elif board_full == True: 
        set_winner("Draw")
        return True
    return False


# Minimax Algorithm implementation to compute the best move based on the state of the board

def get_ai_move(data):
    res = 10
    best_move = (-1,-1)
    # Loop through all the empty cells in data
    # Set the value in empty cell and call minimax. Do this for each empty cell and find the result
    # Since this move is for player O (AI player - represented as -1), we want to pick the cell which gives the lowest value and use that to make the move
    for i in range(3):
        for j in range(3):
            if data[i][j] == 0:
                # apply move
                data[i][j] = O_VAL
                # Apply minimax
                res_of_move = minimax(data, X_VAL)
                # revert move 
                data[i][j] = 0
                if res_of_move < res:
                    res = res_of_move
                    best_move = (i,j)
    return best_move


# Returns the bast result possible based on current state of board and turn(-1,1)
# input : data (game state) and next turn (-1,1)
# If turn = X (1), out of possible results -1, 0, 1 it will return the highest value
# If turn = O (-1), out of possible results -1, 0, 1 it will return the lowest value
def minimax(data, turn):
    (board_full, res) = check_result(data)
    # base case
    if res == 1:
        return 1
    elif res == -1:
        return -1
    elif board_full == True: 
        return 0
    
    # initialize result to a -10 if it's X turn or 10 if it's O's turn
    res = turn * -10
    for i in range(3):
        for j in range(3):
            if data[i][j] == 0:
                # make the move
                data[i][j] = turn
                # apply minimax recursively 
                res_of_move = minimax(data, turn*-1)
                # undo the move before trying the next possible move in the current turn
                data[i][j] = 0
                # if the result of this move leads to a favorable result for the current turn, return this result
                if turn == X_VAL:
                    res = max(res, res_of_move)
                else:
                    res = min(res, res_of_move)
    return res

                

# Begin program

# Initialize game model (data)
init_data()

#main loop
running = True
while running: # We keep running the loop until the user clicks the close button and changes the value of the running var

    # Draw game board based on contents of data 
    draw_grid()
    update_board(data)

    # event handler
    for event in pygame.event.get():
        if game_finished == False:
            if event.type == pygame.MOUSEBUTTONDOWN and clicked == False:
                clicked = True
            if event.type == pygame.MOUSEBUTTONUP and clicked == True:
                # Apply Player 1 move on the board and update the UI
                # Compute cell based on user's click
                pos = pygame.mouse.get_pos()
                cell = get_cell(pos[0], pos[1])
                if is_cell_empty(cell):
                    # Apply user's move 
                    update_data(cell, cell_value)
                     # check the result based on state of data
                    (board_full, res) = check_result(data)
                    # set the winner text
                    process_result(board_full, res)
                    clicked = False
                    if game_finished == False: 
                        # Apply Player 2 (AI) move on the board and update the UI
                        cell_value *= -1
                        # Apply minimax algorithm to compute next move
                        cell = get_ai_move(data)
                        # Apply computed move
                        update_data(cell, cell_value)
                        # reset the move to Player-1 (human) player's turn
                        cell_value *= -1
                        # check the result based on state of data
                        (board_full, res) = check_result(data)
                        # set the winner text
                        process_result(board_full, res)
                else:
                    # Do nothing if you click on cell which is already marked as X or O
                    clicked = False

        if event.type == pygame.QUIT:
            # When user clicks on close window button, this event is triggered. 
            # We end the game by setting the running var to False and the main loop terminates
            running = False

    if game_finished == True:
        # Draw the winner text on the UI
        show_winner(winner)

        # When we click on the screen in this state, we restart a new game by calling reset_data() 
        if event.type == pygame.MOUSEBUTTONDOWN and clicked == False:
            clicked = True
        if event.type == pygame.MOUSEBUTTONUP and clicked == True: 
            # restart a new game if the current game is finished and user clicks on the board
            reset_data() 
            clicked = False

    # We refresh the screen by telling the pygame framework to redraw it based on updated state
    pygame.display.update()
    
pygame.quit()