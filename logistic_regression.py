# ==========================================
# Logistic Regression Module
# Handwritten Digit Recognition
# ==========================================

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


def train_logistic_regression(X_train, y_train, X_test, y_test):

    print("=" * 50)
    print("Training Logistic Regression Model")
    print("=" * 50)

    # Convert images from 28x28 to 784 features
    X_train = X_train.reshape(60000, 784)
    X_test = X_test.reshape(10000, 784)

    # Use only first 10000 images for faster training
    X_train = X_train[:10000]
    y_train = y_train[:10000]

    # Create Logistic Regression Model
    model = LogisticRegression(
    max_iter=200,
    random_state=42
)

    # Train Model
    model.fit(X_train, y_train)

    print("\nModel Training Completed.")

    # Prediction
    prediction = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, prediction)

    print("\nLogistic Regression Accuracy : {:.2f}%".format(accuracy * 100))

    return model