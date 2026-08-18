# ==========================================
# Handwritten Digit Recognition Project
# Module : Data Preprocessing
# Author : Harshada Chandrakant Shejawal
# ==========================================

# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist


def load_dataset():

    print("=" * 50)
    print("Loading MNIST Dataset...")
    print("=" * 50)

    # Load dataset
    (X_train, y_train), (X_test, y_test) = mnist.load_data()

    print("\nDataset Loaded Successfully!")

    print("\nTraining Images :", X_train.shape)
    print("Training Labels :", y_train.shape)

    print("\nTesting Images :", X_test.shape)
    print("Testing Labels :", y_test.shape)

    return X_train, y_train, X_test, y_test


def display_sample_images(X_train, y_train):

    plt.figure(figsize=(10, 5))

    for i in range(10):

        plt.subplot(2, 5, i + 1)

        plt.imshow(X_train[i], cmap='gray')

        plt.title("Digit : " + str(y_train[i]))

        plt.axis("off")

    plt.tight_layout()

    plt.show()


def preprocess_data(X_train, X_test):

    # Normalize images
    X_train = X_train / 255.0
    X_test = X_test / 255.0

    print("\nData Normalized Successfully.")

    return X_train, X_test