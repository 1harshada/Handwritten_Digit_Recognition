# ==========================================
# Handwritten Digit Recognition Project
# Main Program
# Author : Harshada Chandrakant Shejawal
# ==========================================

import os
import warnings

# Hide TensorFlow logs
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

# Hide Python warnings
warnings.filterwarnings("ignore")


# ==========================================
# IMPORT MODULES
# ==========================================

from knn import *
from data_preprocessing import *
from logistic_regression import *
from svm import *
from cnn import *
from evaluation import *
from final_report import *


# ==========================================
# PROJECT START
# ==========================================

print("=" * 60)
print("HANDWRITTEN DIGIT RECOGNITION PROJECT")
print("=" * 60)


# ==========================================
# MODULE 1 : DATA PREPROCESSING
# ==========================================

print("\nLoading and Preparing Dataset...\n")

# Load Dataset
X_train, y_train, X_test, y_test = load_dataset()

# Display Sample Images
display_sample_images(
    X_train,
    y_train
)

# Normalize Images
X_train, X_test = preprocess_data(
    X_train,
    X_test
)

print(
    "\nData Preprocessing Completed Successfully."
)


# ==========================================
# MODULE 2 : LOGISTIC REGRESSION
# ==========================================

print(
    "\nStarting Logistic Regression Model...\n"
)

logistic_model = train_logistic_regression(
    X_train,
    y_train,
    X_test,
    y_test
)

print(
    "\nLogistic Regression Module Completed Successfully."
)


# ==========================================
# MODULE 3 : K-NEAREST NEIGHBORS
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 3 : K-NEAREST NEIGHBORS (KNN)")
print("=" * 60)

knn_model = train_knn(
    X_train,
    y_train,
    X_test,
    y_test
)

print("\n")
print("-" * 60)
print("Module 3 Completed Successfully.")
print("-" * 60)


# ==========================================
# MODULE 4 : SUPPORT VECTOR MACHINE
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 4 : SUPPORT VECTOR MACHINE (SVM)")
print("=" * 60)

svm_model = train_svm(
    X_train,
    y_train,
    X_test,
    y_test
)

print("\n")
print("-" * 60)
print("Module 4 Completed Successfully.")
print("-" * 60)


# ==========================================
# MODULE 5 : CONVOLUTIONAL NEURAL NETWORK
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 5 : CONVOLUTIONAL NEURAL NETWORK (CNN)")
print("=" * 60)

cnn_model = train_cnn(
    X_train,
    y_train,
    X_test,
    y_test
)

print("\n")
print("-" * 60)
print("Module 5 Completed Successfully.")
print("-" * 60)


# ==========================================
# MODULE 6 : DIGIT PREDICTION
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 6 : DIGIT PREDICTION")
print("=" * 60)

print(
    "\nDigit prediction is available through "
    "the DIGIT AI Dashboard."
)

print(
    "Use START RECOGNITION to draw a digit "
    "and get the CNN prediction."
)

print("\nPrediction Module Ready Successfully.")


# ==========================================
# MODULE 7 : MODEL COMPARISON
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 7 : MODEL COMPARISON")
print("=" * 60)

compare_models()

print(
    "\nEvaluation Module Completed Successfully."
)


# ==========================================
# MODULE 8 : FINAL PROJECT REPORT
# ==========================================

print("\n")
print("=" * 60)
print("MODULE 8 : FINAL PROJECT REPORT")
print("=" * 60)

final_report()


# ==========================================
# PROJECT COMPLETION
# ==========================================

print("\n")
print("=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)

print(
    "\nCNN model is ready for handwritten digit recognition."
)

print(
    "\nOpen the DIGIT AI Dashboard and click "
    "START RECOGNITION."
)

print("=" * 60)