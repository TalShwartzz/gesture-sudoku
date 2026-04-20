import pygame
from define import *
import matplotlib.pyplot as plt
from Sudoku_Board_new import *
import hand_detection_new as ht
from Number_Classification import classify_single_image
from PIL import Image
from FingerClick import *
from backgroundremove import *


def is_finger_on_button(adjusted_point, button_x, button_y, width, height):
    return (button_x-width//2<adjusted_point[0]<button_x+width//2) and (button_y-height//2<adjusted_point[1]<button_y+height//2)


# Define button size
button_y = 170
button_w = 140
button_h = 70

# Define Window size
desired_width = 1280
desired_height = 720

# Initialize Pygame
pygame.init()

# Set display dimensions
screen = pygame.display.set_mode((desired_width, desired_height))
pygame.display.set_caption("Sudoku Game")

# Set font and colors
font = pygame.font.SysFont("Comic Sans MS", 32)
title_font = pygame.font.SysFont("Comic Sans MS", 48)  # Larger font for title
text_color = (0, 0, 0)
button_color = (204, 229, 255)
button_hover_color = (153, 204, 255)
title_color = (0, 0, 0)
frame_color = (0, 0, 0)
frame_thickness = 1
bg_color = (255, 255, 255, 100)  # Semi-transparent white background

# Initialize camera
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, desired_width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, desired_width)

# Button parameters
buttons = {
    "Easy": pygame.Rect(50, button_y, button_w, button_h),
    "Medium": pygame.Rect(200, button_y, button_w, button_h),
    "Hard": pygame.Rect(350, button_y, button_w, button_h)
}
button_radius = 20
# Push effect parameters
push_offset = 5  # Amount to move button down and shrink when pressed


def draw_rounded_rect(surface, color, rect, radius, frame_color=None, frame_thickness=0):
    # Draw shadow effect
    shadow_offset = 3
    shadow_color = (0, 0, 0, 50)  # Semi-transparent black for shadow
    shadow_rect = rect.move(shadow_offset, shadow_offset)
    pygame.draw.rect(surface, shadow_color, shadow_rect, border_radius=radius)

    # Draw button
    pygame.draw.rect(surface, color, rect, border_radius=radius)

    # Draw the frame
    if frame_color:
        inner_rect = rect.inflate(-frame_thickness, -frame_thickness)
        pygame.draw.rect(surface, frame_color, inner_rect, border_radius=radius, width=frame_thickness)


running = True
state = "Initial"


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN and state == "Initial":
            mouse_pos = event.pos
            for difficulty, button in buttons.items():
                if button.collidepoint(mouse_pos):
                    print(f"Selected {difficulty} difficulty")
                    state = "Sudoku"
                    break

    ret, frame = cap.read()
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = np.rot90(frame)
    frame = pygame.surfarray.make_surface(frame)

    screen.blit(frame, (0, 0))

    if state == "Initial":
        # Draw semi-transparent background for buttons and text
        bg_surface = pygame.Surface((desired_width, 720), pygame.SRCALPHA)
        bg_surface.fill(bg_color)
        screen.blit(bg_surface, (0, 0))

        # Draw title text
        title_text_surface = title_font.render("START GAME", True, title_color)
        screen.blit(title_text_surface, (50, 30))  # Position the title text
        difficulty_text_surface = font.render("Choose game difficulty:", True, title_color)
        screen.blit(difficulty_text_surface, (50, 100))  # Position the difficulty text

        # Get finger position (assuming you have code to get this)
        finger_pos = pygame.mouse.get_pos()  # Replace this with your actual finger tracking code

        # Draw buttons with push effect
        for difficulty, button in buttons.items():
            # if button.collidepoint(pygame.mouse.get_pos()):
            #     draw_rounded_rect(screen, button_hover_color, button, button_radius, frame_color, frame_thickness)
            if button.collidepoint(finger_pos):
                # Apply push effect
                pushed_button = button.move(0, push_offset)  # Move the button down
                pushed_button.inflate_ip(-push_offset * 2, -push_offset * 2)  # Shrink the button
                draw_rounded_rect(screen, button_color, pushed_button, button_radius, frame_color, frame_thickness)
            # Check for press (replace with your finger press detection method)
            if event.type == pygame.MOUSEBUTTONDOWN:
                print(f"Selected {difficulty} difficulty")
                state = "Sudoku"
                break
            else:
                draw_rounded_rect(screen, button_color, button, button_radius, frame_color, frame_thickness)

            # Render button text
            text_surface = font.render(difficulty, True, text_color)
            screen.blit(text_surface, (button.x + (button_w - text_surface.get_width()) // 2, button.y + (button_h - text_surface.get_height()) // 2))

    pygame.display.flip()

cap.release()
pygame.quit()
