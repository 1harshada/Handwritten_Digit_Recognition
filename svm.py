# ==========================================
# Support Vector Machine (SVM) Module
# Handwritten Digit Recognition Project
# Author : Harshada Chandrakant Shejawal
# ==========================================

from sklearn.svm import SVC
from sklearn.metrics import accuracy_score


def train_svm(X_train, y_train, X_test, y_test):

    print("\n==================================================")
    print("Training Support Vector Machine (SVM) Model")
    print("==================================================")

    # Convert images into 784 features
    X_train = X_train.reshape(60000, 784)
    X_test = X_test.reshape(10000, 784)

    # Use only first 10000 training images
    X_train = X_train[:10000]
    y_train = y_train[:10000]

    # Create SVM Model
    model = SVC(kernel='rbf')

    # Train Model
    model.fit(X_train, y_train)

    print("\nModel Training Completed.")

    # Prediction
    prediction = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, prediction)

    print("\nSVM Accuracy : {:.2f}%".format(accuracy * 100))

    print("\nSupport Vector Machine Module Completed Successfully.")

    return model