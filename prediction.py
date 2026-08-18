import numpy as np
import matplotlib.pyplot as plt

from tensorflow.keras.models import load_model
from tensorflow.keras.datasets import mnist


print("=" * 60)
print("CNN MODEL TEST")
print("=" * 60)

# Load MNIST
print("\nLoading MNIST dataset...")

(X_train, y_train), (X_test, y_test) = mnist.load_data()

print("MNIST dataset loaded successfully.")

# Load CNN model
print("\nLoading CNN model...")

model = load_model("cnn_model.keras")

print("CNN model loaded successfully.")

# Select one test image
index = 25

image = X_test[index]
actual_digit = int(y_test[index])

print("\nActual Digit :", actual_digit)

# Preprocessing
image_input = image.astype("float32") / 255.0

image_input = image_input.reshape(
    1,
    28,
    28,
    1
)

# Prediction
prediction = model.predict(
    image_input,
    verbose=0
)

predicted_digit = int(
    np.argmax(prediction[0])
)

confidence = float(
    np.max(prediction[0]) * 100
)

# Display result
print("\nActual Digit    :", actual_digit)
print("Predicted Digit :", predicted_digit)
print("Confidence      : {:.2f}%".format(confidence))

print("=" * 60)

# Show image
plt.figure(figsize=(4, 4))

plt.imshow(
    image,
    cmap="gray"
)

plt.title(
    f"Actual: {actual_digit} | Predicted: {predicted_digit}"
)

plt.axis("off")

plt.show()