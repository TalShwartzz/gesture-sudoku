import cv2
import random
import numpy as np
from define import *

# This is the line for the main
# draw_numbers_grid(frame, board_x, board_y, board_w, 40)


def draw_numbers_grid(frame, x, y, w, h):
    cell_width = w // 9
    cell_height = h // 9

    # Draw the grid lines
    for i in range(10):  # Draw 10 lines (9 cells )
        # Vertical lines
        cv2.line(frame, (x + i * cell_width, y), (x + i * cell_width, y + h), (0, 0, 0), 1)

    # Horizontal lines
    cv2.line(frame, (x, y), (x + w, y), (0, 0, 0), 1)
    cv2.line(frame, (x, y+h) , (x + w, y+h), (0, 0, 0), 1)

    # Draw the numbers
    for i in range(1):
        for j in range(9):
            cell_x = x + j * cell_width
            cell_y = y + i * cell_height
            # Calculate text size and position for centering
            (text_width, text_height), baseline = cv2.getTextSize(str(i), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
            text_x = cell_x + (cell_width - text_width) // 2 - 2
            text_y = y + 30
            cv2.putText(frame, str(j+1), (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 1)

