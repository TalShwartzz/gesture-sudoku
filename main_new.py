from Sudoku_Board_new import *
import hand_detection_new as ht
from Number_Classification import classify_single_image
from FingerClick import *
from backgroundremove import *
from testing import *


while True:
    # read video frame by frame
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    fgframe = backgroundRemoval(frame)
    drawing_image = np.zeros_like(frame)  # Create a blank image with the same dimensions as the frame
    # Create an overlay with the same size as the frame
    overlay = frame.copy()
    # Draw a rectangle on the overlay
    cv2.rectangle(overlay, (0, 0), (desired_width, desired_height), board_color, -1)
    # Blend the overlay with the original frame
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

    if state == "Start Game":
        cv2.putText(frame, "START GAME", org=(520, 50), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1, color=(0, 0, 0), thickness=2)

        # Choose side
        cv2.putText(frame, "What is your strong hand?", org=(420, 100), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1, color=(0, 0, 0), thickness=2)
        # Right hand
        create_button(frame, 670, 120, "Right")
        adjusted_point_rh = ht.Finger_Tracking(fgframe, 650, 150, button_w, button_h)
        # Left hand
        create_button(frame, 470, 120, "Left")
        adjusted_point_lh = ht.Finger_Tracking(fgframe, 450, 150, button_w, button_h)

        if adjusted_point_rh is not None:
            board_x, draw_x, button_x = 850, 850, 10
            position_timer = (50, 50)
            # state = "Initial"
            flag_rh = True
            if flag_rh is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_rh = None
                    adjusted_point_b = None
                    state = "Initial"
            else:
                adjusted_point_rh = None
                finger_detected_time = None
        elif adjusted_point_lh is not None:
            board_x, draw_x, button_x = 100, 100, 1000
            position_timer = (1100, 50)
            # state = "Initial"
            flag_lh = True
            if flag_lh is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_lh = None
                    adjusted_point_lh = None
                    state = "Initial"
            else:
                adjusted_point_lh = None
                finger_detected_time = None

    if state == "Initial":
        # Choose game difficulty
        cv2.putText(frame, "Choose game difficulty:", org=(420, 50), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1, color=(0, 0, 0), thickness=2)
        # Easy button
        create_button(frame, 400,80, "Easy")
        adjusted_point_e = ht.Finger_Tracking(fgframe, 400, 80, button_w, button_h)

        # Medium button
        create_button(frame, 550,80, "Medium")
        adjusted_point_m = ht.Finger_Tracking(fgframe, 550, 80, button_w, button_h)

        # Hard button
        create_button(frame, 700,80, "Hard")
        adjusted_point_h = ht.Finger_Tracking(fgframe, 700, 80, button_w, button_h)

        # Choosing Difficulty
        if adjusted_point_e is not None:
            flag_e = True
            flag_e, difficulty, finger_detected_time = check_if_clicked(adjusted_point_e, finger_detected_time, "Easy", flag_e)
        elif adjusted_point_m is not None:
            flag_m = True
            flag_m, difficulty, finger_detected_time = check_if_clicked(adjusted_point_m, finger_detected_time, "Medium", flag_m)
        elif adjusted_point_h is not None:
            flag_h = True
            flag_h, difficulty, finger_detected_time = check_if_clicked(adjusted_point_h, finger_detected_time, "Hard", flag_h)
        else:
            finger_detected_time = None
            difficulty = None
        if difficulty is not None:
            board = np.zeros((9, 9), dtype="int8")
            if Solve_Sudoku(board, -1):
                solved_sudoku = board.copy()
                unsolved_sudoku = generate_unsolved_sudoku(board, difficulty)  # Generate the Sudoku board
                state = "Sudoku"

    if state == "Sudoku":

        if start_time is None:
            # Start the timer for the first time when entering Sudoku state from Initial state
            start_time = time.time() - elapsed_time

        # Calculate elapsed time
        elapsed_time = int(time.time() - start_time)
        timer_text = time.strftime("%M:%S", time.gmtime(elapsed_time))

        # Create an overlay with the same size as the frame
        overlay = frame.copy()
        # Draw a rectangle on the overlay
        cv2.rectangle(overlay, (board_x, board_y), (board_x + board_w, board_y + board_h), board_color, -1)
        # Blend the overlay with the original frame
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
        # Draw Sudoku board
        draw_sudoku_grid(frame, board_x, board_y, board_w, board_h, unsolved_sudoku)
        cv2.putText(frame, timer_text, position_timer, fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1, color=(0, 0, 0),
                    thickness=2)

        # Dot on index finger
        adjusted_point_b = ht.Finger_Tracking(fgframe, board_x, board_y, board_w, board_h)
        cv2.circle(frame, adjusted_point_b, 10, color, -1)

        if adjusted_point_b is not None:
            # Calculate cell coordinates based on adjusted point
            cell_x = adjusted_point_b[0] - board_x
            cell_y = adjusted_point_b[1] - board_y
            cell_width = board_w // 9
            cell_height = board_h // 9

            # Calculate column and row indices
            cell_col = cell_x // cell_width
            cell_row = cell_y // cell_height

            # If cell is empty
            flag = choose_cell(cell_row, cell_col, unsolved_sudoku)
            if flag is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag = None
                    adjusted_point_b = None
                    state = "Number"
            else:
                adjusted_point_b = None
                finger_detected_time = None

        # Define Restart button
        create_button(frame, button_x, 600, "Restart")
        adjusted_point_r = ht.Finger_Tracking(fgframe, 10, 600, button_w, button_h)
        if adjusted_point_r is not None:
            # state = "Start Game"
            flag_r = True
            if flag_r is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_r = None
                    adjusted_point_r = None
                    state = "Start Game"
            else:
                adjusted_point_r = None
                finger_detected_time = None

        # Define Pause button
        create_button(frame, button_x + 140, 600, "Pause")
        adjusted_point_p = ht.Finger_Tracking(fgframe, 150, 600, button_w, button_h)
        if adjusted_point_p is not None:
            start_paused_time = time.time()  # Stop the timer and store the paused time
            # state = "Pause"
            flag_p = True
            if flag_p is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_p = None
                    adjusted_point_p = None
                    state = "Pause"
            else:
                adjusted_point_p = None
                finger_detected_time = None

    if state == "Number":
        # Text on screen
        cv2.putText(frame, "Please write a number:", org=(draw_x - 50, 80), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1, color=(0, 0, 0), thickness=2)
        cv2.rectangle(frame, (draw_x, draw_y), (draw_x + draw_w, draw_y + draw_h), (0, 0, 0), 2)

        # create_button(frame, 235, 80, "Keyboard")

        # Create an overlay with the same size as the frame
        overlay = frame.copy()
        # Draw a rectangle on the overlay
        cv2.rectangle(overlay, (draw_x, draw_y), (draw_x + draw_w, draw_y + draw_h), board_color, -1)
        # Blend the overlay with the original frame
        cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

        # Drawing a number
        adjusted_point_d = ht.Finger_Tracking(fgframe, draw_x, draw_y, draw_w, draw_h)
        if adjusted_point_d is not None:
            # Start drawing conditions
            if (draw_x <= adjusted_point_d[0] <= draw_x + draw_w) and (draw_y <= adjusted_point_d[1] <= draw_y + draw_h):
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    color = (255, 0, 0)  # Change to blue dot after 3 seconds
                    blue_dot_time = time.time()
                    # Draw a cursor at the position
                    cv2.line(frame, (adjusted_point_d[0] - 15, adjusted_point_d[1]), (adjusted_point_d[0] + 15, adjusted_point_d[1]), color, 2)
                    cv2.line(frame, (adjusted_point_d[0], adjusted_point_d[1] - 15), (adjusted_point_d[0], adjusted_point_d[1] + 15), color, 2)
                    # Add the cursor position to the trajectory list
                    trajectory.append(adjusted_point_d)
            else:
                color = (0, 0, 255)  # Red dot if not in the blank rectangle

            # Draw the trajectory
            if color == (255, 0, 0):
                smoothed_trajectory = ht.smooth_trajectory(trajectory)
                for i in range(len(smoothed_trajectory) - 1):
                    # Draw on both the frame and the drawing image
                    cv2.line(frame, smoothed_trajectory[i], smoothed_trajectory[i + 1], (255, 0, 0), 10)
                    cv2.line(drawing_image, smoothed_trajectory[i], smoothed_trajectory[i + 1], (255, 0, 0), 13)

            # Conditions to stop drawing
            if len(trajectory) > 5:
                if drawing_still_time is None:
                    drawing_still_time = time.time()
                elif time.time() - drawing_still_time >= 5:
                    drawing_complete = True
            else:
                drawing_still_time = None

            # Draw the dot on the index finger
            cv2.circle(frame, adjusted_point_d, 10, color, -1)

        # After finishing drawing
        if drawing_complete:
            # Crop the area of interest from the drawing_image
            roi_image = drawing_image[draw_y:draw_y + draw_h, draw_x:draw_x + draw_w]
            # Convert the cropped image to grayscale and binarize it
            blue_channel = roi_image[:, :, 0]  # Extract the blue channel
            _, binary_image = cv2.threshold(blue_channel, 127, 255, cv2.THRESH_BINARY)
            binary_image_28x28 = cv2.resize(binary_image, (28, 28), interpolation=cv2.INTER_NEAREST)

            try:
                # Classify the captured 28 x 28 image
                label = classify_single_image(binary_image_28x28)
                # Print the classified number
                print(f'The classified number is: {label}')
            except Exception as e:
                print(f"An error occurred: {e}")

            # Update sudoku board
            unsolved_sudoku, title = Play_Sudoku(frame, solved_sudoku, unsolved_sudoku, cell_row, cell_col, label)
            # Reset the state and trajectory
            drawing_complete = False  # Reset for next drawing
            trajectory = []
            drawing_image = np.zeros_like(frame)
            color = (0, 0, 255)
            finger_detected_time = None
            state = "Text"
            # Stop the timer and store the paused time
            paused_time = time.time()

        else:
            drawing_complete = False
            drawing_image = np.zeros_like(frame)

        # Define Restart button
        create_button(frame, 10, 600, "Restart")
        adjusted_point_r = ht.Finger_Tracking(fgframe, 10, 600, button_w, button_h)
        if adjusted_point_r is not None:
            # state = "Start Game"
            flag_r = True
            if flag_r is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_r = None
                    adjusted_point_r = None
                    state = "Start Game"
            else:
                adjusted_point_r = None
                finger_detected_time = None

        # Define Pause button
        create_button(frame, 150, 600, "Pause")
        adjusted_point_p = ht.Finger_Tracking(fgframe, 150, 600, button_w, button_h)
        if adjusted_point_p is not None:
            # Stop the timer and store the paused time
            start_paused_time = time.time()
            # state = "Pause"
            flag_p = True
            if flag_p is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_p = None
                    adjusted_point_p = None
                    state = "Pause"
            else:
                adjusted_point_p = None
                finger_detected_time = None

        # # Define Reset button
        # create_button(frame, 450, 10, "Reset")

        # Finishing Game
        if np.array_equal(solved_sudoku, unsolved_sudoku):
            if text_timer is None:
                text_timer = time.time()
            elif time.time() - text_timer >= 2:
                text_timer = None
                state = "Final"

    if state == "Text":
        cv2.putText(frame, title, org=(280, 150), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=2,color=(0, 0, 0), thickness=2)
        if text_timer is None:
            text_timer = time.time()
        elif time.time() - text_timer >= 2:
            text_timer = None
            state = "Sudoku"
            # if np.array_equal(solved_sudoku, unsolved_sudoku):
            #     state = "Start Game"
            # else:
            #     state = "Sudoku"

    if state == "Pause":

        # Text on screen
        cv2.putText(frame, "Game Paused", org=(500, 50), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1,color=(0, 0, 0), thickness=2)
        # Define resume button
        create_button(frame, 550, 80, "Resume")
        adjusted_point_re = ht.Finger_Tracking(fgframe, 550, 80, button_w, button_h)
        if adjusted_point_re is not None:
            # Stop the timer and store the paused time
            stop_paused_time = time.time()
            start_time = start_time - start_paused_time + stop_paused_time
            # state = "Sudoku"
            flag_re = True
            if flag_re is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_re = None
                    adjusted_point_re = None
                    state = "Suadoku"
            else:
                adjusted_point_re = None
                finger_detected_time = None

    if state == "Final":
        # Display the final time in the "Final" state
        final_time_text = time.strftime("%M:%S", time.gmtime(elapsed_time))
        cv2.putText(frame, f"Final Time: {final_time_text}", (500, 100), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=1,
                    color=(255, 51, 153), thickness=2)

        cv2.putText(frame, "Thank you for playing!", org=(260, 150), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=2,
                    color=(255, 51, 153), thickness=6)
        cv2.putText(frame, "We hope to see you again", org=(200, 200), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=2,
                    color=(255, 51, 153), thickness=6)
        # Define Restart button
        create_button(frame, 10, 600, "Restart")
        adjusted_point_r = ht.Finger_Tracking(fgframe, 10, 600, button_w, button_h)
        if adjusted_point_r is not None:
            # state = "Start Game"
            flag_r = True
            if flag_r is True:
                if finger_detected_time is None:
                    finger_detected_time = time.time()
                elif time.time() - finger_detected_time >= 2:
                    finger_detected_time = None
                    flag_r = None
                    adjusted_point_r = None
                    state = "Start Game"
            else:
                adjusted_point_r = None
                finger_detected_time = None

        # # Text on screen
        # cv2.putText(frame, "Thank you for playing!", org=(260, 150), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=2, color=(255, 51, 153), thickness=6)
        # cv2.putText(frame, "We hope to see you again", org=(200, 200), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=2, color=(255, 51, 153), thickness=6)
        # # Define Restart button
        # create_button(frame, 10, 600, "Restart")
        # adjusted_point_r = ht.Finger_Tracking(fgframe, 10, 600, button_w, button_h)
        # if adjusted_point_r is not None:
        #     state = "Start Game"

    # Resume the timer if returning to Sudoku state from Pause or Text
    if state == "Sudoku" and paused_time:
        elapsed_time += time.time() - paused_time
        paused_time = None

    cv2.imshow('Sudoku Game', frame)
    k = cv2.waitKey(30) & 0xff  # exit if Esc is pressed
    if k == 27:
        break

cap.release()
cv2.destroyAllWindows()
if os.path.exists("backgroundFrame.jpg"):
    # Delete the file
    os.remove("backgroundFrame.jpg")
    print(f"File '{"backgroundFrame.jpg"}' has been deleted.")


