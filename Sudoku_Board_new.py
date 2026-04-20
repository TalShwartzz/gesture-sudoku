import cv2
import random
import numpy as np
from define import *

board_x = 850
board_y = 70
board_w = 360
board_h = 360

def generate_unsolved_sudoku(board, difficulty="Easy"):
    # Predefined fully solved Sudoku board
    count, done = 0, False
    if difficulty == "Easy":
        print("Easy Difficulty Puzzle Generating...\n\n")
        upper_limit = 35
    elif difficulty == "Medium":
        print("Medium Difficulty Puzzle Generating...\n\n")
        upper_limit = 41
    else:
        print("Hard Difficulty Puzzle Generating...\n\n")
        upper_limit = 47

    while True:
        i = random.randint(0, 8)
        j = random.randint(0, 8)
        if count <= upper_limit:
            if board[i, j] != 0:
                # Skip if the cell contains a 6
                if board[i, j] == 6:
                    continue

                not_check = board[i, j]
                board[i, j] = 0
                board_copy = board.copy()

                if Solve_Sudoku(board_copy, not_check):
                    board[i, j] = not_check
                    continue

                row_start = (i // 3) * 3
                col_start = (j // 3) * 3

                if difficulty == "Easy":
                    if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 5:
                        board[i, j] = not_check
                        continue
                elif difficulty == "Medium":
                    if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 4:
                        board[i, j] = not_check
                        continue
                else:
                    if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 3:
                        board[i, j] = not_check
                        continue

                count += 1
        else:
            done = True
            return board
# def generate_unsolved_sudoku(board, difficulty="Easy"):
#     # Predefined fully solved Sudoku board
#     count, done = 0, False
#     if difficulty == "Easy":
#         print("Easy Difficulty Puzzle Generating...\n\n")
#         upper_limit = 35
#     elif difficulty == "Medium":
#         print("Medium Difficulty Puzzle Generating...\n\n")
#         upper_limit = 41
#     else:
#         print("Hard Difficulty Puzzle Generating...\n\n")
#         upper_limit = 47
#     while True:
#         i = random.randint(0, 8)
#         j = random.randint(0, 8)
#         if count <= upper_limit:
#             if board[i, j] != 0:
#                 not_check = board[i, j]
#                 board[i, j] = 0
#                 board_copy = board
#                 if Solve_Sudoku(board_copy, not_check):
#                     board[i, j] = not_check
#                     continue
#                 row_start = (i // 3) * 3
#                 col_start = (j // 3) * 3
#                 if difficulty is "Easy":
#                     if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 5:
#                         board[i, j] = not_check
#                         continue
#                 elif difficulty is "Medium":
#                     if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 4:
#                         board[i, j] = not_check
#                         continue
#                 else:
#                     if np.count_nonzero(board[row_start:row_start + 3, col_start:col_start + 3]) < 3:
#                         board[i, j] = not_check
#                         continue
#                 count += 1
#         else:
#             done = True
#             return board


def draw_sudoku_grid(frame, x, y, w, h, board):
    cell_width = w // 9
    cell_height = h // 9

    # Draw the grid lines
    for i in range(10):  # Draw 10 lines (9 cells + 1 outer border)
        # Vertical lines
        cv2.line(frame, (x + i * cell_width, y), (x + i * cell_width, y + h), (0, 0, 0), 1 if i % 3 else 2)
        # Horizontal lines
        cv2.line(frame, (x, y + i * cell_height), (x + w, y + i * cell_height), (0, 0, 0), 1 if i % 3 else 2)

    # Draw the numbers
    for i in range(9):
        for j in range(9):
            number = board[i][j]
            if number != 0:
                cell_x = x + j * cell_width
                cell_y = y + i * cell_height
                # Calculate text size and position for centering
                (text_width, text_height), baseline = cv2.getTextSize(str(number), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                text_x = cell_x + (cell_width - text_width) // 2
                text_y = cell_y + (cell_height + text_height) // 2
                cv2.putText(frame, str(number), (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            else:
                cell_x = x + j * cell_width
                cell_y = y + i * cell_height
                # Calculate text size and position for centering
                (text_width, text_height), baseline = cv2.getTextSize(str(number), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                text_x = cell_x + (cell_width - text_width) // 2
                text_y = cell_y + (cell_height + text_height) // 2
                cv2.putText(frame, str(" "), (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)


# This function finds...well...an empty cell
def Find_Empty_Cell(board):
    for i in range(9):
        for j in range(9):
            if board[i,j] == 0:
                row = i
                col = j
                Fill_Chk = 1
                res = np.array([row,col,Fill_Chk],dtype="int8")
                return res
    res = np.array([-1,-1,0])
    return res


def choose_cell(row, col, Unsolved_Board):
    if Unsolved_Board[row, col] == 0:
        return True
    elif Unsolved_Board[row, col] != 0:
        return False


# This function checks the validity of a number at a given position in the puzzle
# Done according to sudoku rules
def Check_Validity(board, row, col, num):
    row_start = (row//3)*3
    col_start = (col//3)*3
    if num in board[:, col] or num in board[row, :]:
        return False
    if num in board[row_start:row_start+3, col_start:col_start+3]:
        return False
    return True


# Input of the row, column and number to check is done here, so essentially playing the game lol
def Play_Sudoku(frame, Solved_board, Unsolved_board, row, col, number_check):
    while True:
        # number_check = int(input("Enter the number(or press 10 to exit):"))
        if number_check != 10:
            if Unsolved_board[row, col] == 0:
                # print(Solved_Board[row, col])
                if Solved_board[row, col] == number_check:
                    print("Correct! Updated board:")
                    Unsolved_board[row, col] = number_check
                    # draw_sudoku_grid(Unsolved_Board)
                    return Unsolved_board, "Correct! Updating board.."
                else:
                    print("Incorrect!Updated board:")
                    return Unsolved_board, "Incorrect, Try again"
            else:
                print("That location is already correctly filled!")
            if np.array_equal(Solved_board, Unsolved_board):
                print("Congrats on solving the sudoku!")
                break
        else:
            print("\nThe solved board is:")
            draw_sudoku_grid(frame, board_x, board_y, board_w, board_h, Solved_board)
            print("\nThank you for playing!\nWe hope to see you again.")
            return


# Solving any unsolved sudoku puzzle is done here, first call generates a solved puzzle
# Uses a backtracking algorithm
def Solve_Sudoku(board, not_check):
    x = Find_Empty_Cell(board)
    if x[2] == 0:
        return True
    else:
        row = x[0]
        col = x[1]
        for i in np.random.permutation(10):
            if i != 0 and i != not_check:
                if Check_Validity(board, row, col, i):
                    board[row, col] = i
                    if Solve_Sudoku(board, not_check):
                        return True
                    board[row, col] = 0
    return False


# # Inputs difficulty and initializes playing board
# def main():
#     ch = int(input("Hello!Choose the level of difficulty-\n1.Easy\n2.Medium\n3.Hard\nYour choice:"))
#     if ch == 1:
#         difficulty = "Easy"
#     elif ch == 2:
#         difficulty = "Medium"
#     else:
#         difficulty = "Hard"
#     board = np.zeros((9,9),dtype="int8")
#     if Solve_Sudoku(board,-1):
#         Solved_Board = board.copy()
#         print("\n\nThe unsolved puzzle is:\n")
#         Generate_Unsolved_Puzzle(board,difficulty)
#         Print_Board(board)
#         Unsolved_Board = board.copy()
#         Play_Sudoku(Solved_Board,Unsolved_Board)
#     else:
#         print("The board is not possible!")
#     return
