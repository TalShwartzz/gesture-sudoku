import numpy as np
import cv2
import time
from PIL import Image, ImageDraw, ImageFont

global board


# Camera and img
def GetImage(cap):
    ret = False
    i = 0
    while not ret:
        ret, img = cap.read()
        if i != 0:
            print("Try to get image: ", i, "times")
        i += 1
    return cv2.flip(img, 1)


# Define Window size
desired_width = 1280
desired_height = 920

# Initialize the camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, desired_width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, desired_height)

# Define button
button_y = 100
button_w = 120
button_h = 70
button_color = (255, 229, 204)


def create_button(frame, button_x,button_y, text):
    # if text == "Reset":
        # button_h = 50
    # Draw the button outline and background
    cv2.rectangle(frame, (button_x, button_y), (button_x + button_w, button_y + button_h), (0, 0, 0), 2)
    cv2.rectangle(frame, (button_x, button_y), (button_x + button_w, button_y + button_h), button_color, -1)
    # Define font and scale
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.8
    font_color = (0, 0, 0)
    thickness = 2
    # Get text size
    (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    # Calculate the position for centered text
    text_x = button_x + (button_w - text_width) // 2
    text_y = button_y + (button_h + text_height) // 2
    # Put text on the button
    cv2.putText(frame, text, (text_x, text_y), font, font_scale, font_color, thickness)


# Define Sudoku Board
board_y = 70
board_w = 360
board_h = 360

# Timers
state_start_time = time.time()  # Track when the state was entered
last_number = None
finger_detected_time = None
blue_dot_time = None
finger_still_time = None
drawing_still_time = None
finger_detected_time_e = None
finger_detected_time_m = None
finger_detected_time_h = None
text_timer = None

# Define Writing Board
draw_y = board_y + 80
draw_w = 250
draw_h = 250
blank_color = (0, 0, 0)  # Start with black color
previous_point = None

# Start Hand Tracking on initial state
state = "Start Game"  # Start Game
difficulty = None

# Initialize variables
start_time = None
elapsed_time = 0
paused_time = 0

timer_running = False

# Set the font and location for the timer
board_color = (0, 255, 0)  # Green color for the board
alpha = 0.5  # Blend ratio
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 1
font_color = (0, 0, 0)
thickness = 2

# List to keep track of cursor positions for trajectory
trajectory = []
solved_sudoku = np.zeros((9, 9), dtype="int8")
unsolved_sudoku = np.zeros((9, 9), dtype="int8")
color = (0, 0, 255)  # Default color (red)
color_d = (255, 0, 0)  # Change to blue dot after 3 seconds

# Flags
flag_rh = False
flag_lh = False

flag = False
flag_e = False
flag_m = False
flag_h = False

flag_r = False
flag_p = False
flag_re = False

drawing_complete = False
next_stage = None

# backgroundRemoval
takeBgframe = False
backgroundFileName = 'backgroundFrame.jpg'
diffThres = 15.0
grayDiffThres = 2
FgNoiseThres = 5

# Kernels
KERNEL1 = np.ones((3, 3), np.uint8)
MaxPixelIntensity = 255
GAUSSIAN_KERNEL_SIZE = 5
GAUSSIAN_KERNEL_DIVIATION = 7

# Define transparency color
alpha = 0.2
board_color = (255, 255, 255)
