# ==========================================
# Convolutional Neural Network (CNN) Module
# Handwritten Digit Recognition Project
# Author : Harshada Chandrakant Shejawal
# ==========================================

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical


def train_cnn(X_train, y_train, X_test, y_test):

    print("\n==================================================")
    print("MODULE 5 : CONVOLUTIONAL NEURAL NETWORK (CNN)")
    print("==================================================")

    print("\nPreparing Data for CNN...")

    # Reshape images
    X_train = X_train.reshape(60000, 28, 28, 1)
    X_test = X_test.reshape(10000, 28, 28, 1)

    # One-Hot Encoding
    y_train = to_categorical(y_train)
    y_test = to_categorical(y_test)

    print("Data Prepared Successfully.")

    print("\nBuilding CNN Model...")

    # Create CNN Model
    model = Sequential()

    model.add(
        Conv2D(
            32,
            (3, 3),
            activation='relu',
            input_shape=(28, 28, 1)
        )
    )

    model.add(MaxPooling2D(pool_size=(2, 2)))

    model.add(Flatten())

    model.add(Dense(128, activation='relu'))

    model.add(Dense(10, activation='softmax'))

    print("CNN Model Created Successfully.")

    # Compile Model
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    print("\nTraining CNN Model...")

    model.fit(
        X_train,
        y_train,
        epochs=5,
        batch_size=64,
        validation_split=0.1,
        verbose=1
    )

    print("\nTraining Completed.")

    # Evaluate
    loss, accuracy = model.evaluate(
        X_test,
        y_test,
        verbose=0
    )

    print("\nCNN Accuracy : {:.2f}%".format(accuracy * 100))

    # Save Model
    model.save("cnn_model.keras")

    print("\nCNN Model Saved Successfully.")

    print("\nCNN Module Completed Successfully.")

    return model