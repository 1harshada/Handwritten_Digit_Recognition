# ============================================================
# K-Nearest Neighbors Module
# Handwritten Digit Recognition Project
# Author : Harshada Chandrakant Shejawal
# ============================================================

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

import warnings
warnings.filterwarnings("ignore")


def train_knn(X_train, y_train, X_test, y_test):

    print("\n")
    print("-" * 60)
    print("Training K-Nearest Neighbors (KNN) Model...")
    print("-" * 60)

    # Convert images into one-dimensional vectors
    X_train = X_train.reshape(60000, 784)
    X_test = X_test.reshape(10000, 784)

    # Reduce training data for faster execution
    X_train = X_train[:10000]
    y_train = y_train[:10000]

    # Create KNN Model
    model = KNeighborsClassifier(
        n_neighbors=3
    )

    # Train Model
    model.fit(X_train, y_train)

    print("\n✓ Model Training Completed.")

    # Prediction
    prediction = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, prediction)

    print("\n✓ KNN Accuracy : {:.2f}%".format(accuracy * 100))

    return model