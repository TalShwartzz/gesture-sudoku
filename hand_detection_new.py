import cv2
import numpy as np
import scipy


def imageFiltering(frame, x, y, w, h):
    # area of interest (ROI)
    ROI = frame[y:y + h, x:x + w]

    # applying gaussian blurr to reduce the noise
    blur = cv2.GaussianBlur(ROI, (5, 5), 0)
    # converting from coloured to HSV
    hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)
    # applying a mask which makes skin color white and others black
    mask = cv2.inRange(hsv, np.array([2, 50, 50]), np.array([20, 255, 255]))
    # reducing noise
    filtered = cv2.GaussianBlur(mask, (3, 3), 0)
    ret, thresh = cv2.threshold(filtered, 127, 255, 0)
    thresh = cv2.GaussianBlur(thresh, (5, 5), 0)

    # finding contours in the image
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    return ROI, thresh, contours


# def smooth_trajectory(trajectory, window_size=5):
#     smoothed = []
#     for i in range(len(trajectory)):
#         window = trajectory[max(0, i - window_size + 1):i + 1]
#         avg_x = np.mean([pt[0] for pt in window])
#         avg_y = np.mean([pt[1] for pt in window])
#         smoothed.append((int(avg_x), int(avg_y)))
#     return smoothed

def smooth_trajectory(trajectory, sigma=2):
    """
    Smooth the trajectory using a Gaussian filter.

    Parameters:
    - trajectory: List of tuples (x, y) representing the points.
    - sigma: Standard deviation for Gaussian kernel. Higher values mean more smoothing.

    Returns:
    - List of tuples (x, y) with smoothed trajectory.
    """
    # Convert the trajectory to a numpy array for processing
    trajectory_array = np.array(trajectory)

    # Apply Gaussian filter to x and y coordinates separately
    smoothed_x = scipy.ndimage.gaussian_filter1d(trajectory_array[:, 0], sigma=sigma)
    smoothed_y = scipy.ndimage.gaussian_filter1d(trajectory_array[:, 1], sigma=sigma)

    # Combine the smoothed x and y coordinates
    smoothed_trajectory = list(zip(smoothed_x, smoothed_y))

    # Convert the result back to a list of tuples with integer coordinates
    smoothed_trajectory = [(int(x), int(y)) for x, y in smoothed_trajectory]

    return smoothed_trajectory


def Finger_Tracking(frame, x, y, w, h):
    # Finger Tracking
    ROI, thresh, contours = imageFiltering(frame, x, y, w, h)
    try:
        if contours:
            contour = max(contours, key=lambda x: cv2.contourArea(x), default=0)
            hull = cv2.convexHull(contour, returnPoints=False)
            defects = cv2.convexityDefects(contour, hull)

            if defects is not None and len(defects) > 0:
                # Identifying possible finger tips
                finger_tips = []
                for i in range(defects.shape[0]):
                    s, e, f, d = defects[i, 0]
                    start = tuple(contour[s][0])
                    end = tuple(contour[e][0])
                    far = tuple(contour[f][0])

                    # Store the end points which can be tips of fingers
                    if i == 0 or end[1] < finger_tips[-1][1]:  # Check Y to find the highest points
                        finger_tips.append(end)

                # If multiple finger tips, pick the highest one (the one with minimum Y)
                if finger_tips:
                    index_finger_tip = min(finger_tips, key=lambda point: point[1])
                    adjusted_point = (index_finger_tip[0] + x, index_finger_tip[1] + y)
                    return adjusted_point

            # Fallback to using highest point if no defects are found
            highest_point = tuple(contour[contour[:, :, 1].argmin()][0])
            adjusted_point = (highest_point[0] + x, highest_point[1] + y)
            return adjusted_point

    except Exception as e:
        pass

