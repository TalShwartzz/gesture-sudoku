import time
from define import *


def check_if_clicked(adjusted_point, finger_detected_time, next_step, flag):
    if flag is True:
        if adjusted_point is not None:
            if finger_detected_time is None:
                finger_detected_time = time.time()
            elif time.time() - finger_detected_time >= 2:
                flag = False
                output = next_step
                finger_detected_time = None
                return flag, output, finger_detected_time
        else:
            finger_detected_time = None
            flag = False
    return flag, None, finger_detected_time
