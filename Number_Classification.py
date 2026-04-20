import time
import numpy as np
import pandas as pd
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix
import cv2
import joblib


def process_image(img_array):
    # Ensure the image is in grayscale (if not already)
    if len(img_array.shape) == 3 and img_array.shape[2] == 3:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
    # Resize the image to 28x28
    img_resized = cv2.resize(img_array, (28, 28))
    # Flatten the array to a vector of length 784
    img_vector = img_resized.flatten()
    # Convert pixel values to a string list
    pixel_str_list = [str(value) for value in img_vector]
    return pixel_str_list, None


# Function to perform SVM classification
def svm_classifing(X_train, y_train, X_test, kernel_type, y_test=None):
    start_time = time.time()
    # if kernel_type == 'poly':
    #     svclassifier = SVC(kernel=kernel_type, degree=8)
    # else:
    #     svclassifier = SVC(kernel=kernel_type)

    # Load the saved SVM model
    svclassifier = joblib.load('svm_digit_classifier_shuffle.pkl')
    # print("fitting")
    # svclassifier.fit(X_train, y_train)
    print("prediction")
    y_pred = svclassifier.predict(X_test)
    print("after_pred")
    training_time = time.time() - start_time
    score = None
    if y_test is not None:
        print("scoring")
        score = svclassifier.score(X_test, y_test)
        print(f"*********************************************************************************")
        print(f"Training time for {kernel_type} with length {len(X_train)}: --- {training_time:.2f} seconds ---")
        print(f"*********************************************************************************")
        print(f"Score = {score:.2f}")
        print(confusion_matrix(y_test, y_pred))
        print(classification_report(y_test, y_pred))
    return y_pred, score


def classify_single_image(image):
    state_start_time = time.time()  # Track when the state was entered
    print(f" image shape: {image.shape}")
    # Process the image
    img_array = np.array(image)
    pixels, _ = process_image(img_array)

    # Convert the pixel values to a numpy array and reshape to 2D (1 sample, 784 features)
    pixels_array = np.array(pixels).astype(float).reshape(1, -1)

    # df = pd.read_csv('mnist_handwritten_train.csv', sep=',', header=None)
    df = pd.read_csv('mnist_handwritten0.csv', sep=',', header=None)

    # (train set: image indexes 0-10000) and (test set: image indexes 20000-21000)
    x_train = df.iloc[:10000, 1:]
    Y_train = df.iloc[:10000, 0]
    print("before labeling")
    label, _ = svm_classifing(x_train, Y_train, pixels_array, 'rbf')
    # label, _ = svm_classifing(x_train, Y_train, pixels_array, 'linear')
    print(f'The time is: {time.time() - state_start_time}')
    return label
