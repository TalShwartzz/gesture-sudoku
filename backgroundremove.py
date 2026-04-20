import cv2
import numpy as np
import os
import define


def backgroundRemoval(frame):
    # Check if the background file exists
    if not os.path.exists(define.backgroundFileName):
        # Capture the first frame and save it as the background frame
        bgReference = frame
        # if define.ret:
        cv2.imwrite(define.backgroundFileName, bgReference)
        print("Background frame saved successfully.")
        # else:
        #     print("Failed to capture the background frame.")
    else:
        # Load the background image if it already exists
        bgReference = cv2.imread(define.backgroundFileName)

    # Update background reference if needed
    if define.takeBgframe:
        bgReference = frame
        cv2.imwrite(define.backgroundFileName, bgReference)
        define.takeBgframe = False

    # Compute the absolute difference between the frame and background reference
    diff1 = cv2.subtract(frame, bgReference)
    diff2 = cv2.subtract(bgReference, frame)
    diff = diff1 + diff2

    # Threshold to filter out minor differences
    diff[abs(diff) < define.diffThres] = 0

    # Convert to grayscale
    grayDiff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    grayDiff[np.abs(grayDiff) < define.grayDiffThres] = 0
    fgMask = grayDiff

    # Opening to reduce noise
    fgMask = cv2.erode(fgMask, define.KERNEL1, iterations=2)
    fgMask = cv2.dilate(fgMask, define.KERNEL1, iterations=2)
    fgMask[fgMask > define.FgNoiseThres] = define.MaxPixelIntensity

    # Apply the foreground mask to extract foreground image
    fgImage = cv2.bitwise_and(frame, frame, mask=fgMask)

    return fgImage