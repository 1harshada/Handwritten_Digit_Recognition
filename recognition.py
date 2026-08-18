# ============================================================
# DIGIT AI - HANDWRITTEN DIGIT RECOGNITION
# Module : Recognition
# ============================================================

import os
import tkinter as tk
from tkinter import messagebox

import numpy as np
from PIL import Image, ImageDraw
from tensorflow.keras.models import load_model

from database import get_connection


# ============================================================
# OPEN RECOGNITION WINDOW
# ============================================================

def open_recognition(user_id):

    # --------------------------------------------------------
    # Validate logged-in user
    # --------------------------------------------------------

    if user_id is None:
        messagebox.showerror(
            "Session Error",
            "No logged-in user found.\n\n"
            "Please login again."
        )
        return

    try:
        current_user_id = int(user_id)
    except (ValueError, TypeError):
        messagebox.showerror(
            "Session Error",
            "Invalid user session.\n\n"
            "Please login again."
        )
        return

    print()
    print("=" * 50)
    print("DIGIT AI - RECOGNITION")
    print("Current User ID:", current_user_id)
    print("=" * 50)

    # ========================================================
    # RECOGNITION WINDOW
    # ========================================================

    recognition_window = tk.Toplevel()
    recognition_window.title("DIGIT AI - Digit Recognition")
    recognition_window.geometry("900x750")
    recognition_window.configure(bg="#f4f7fb")
    recognition_window.resizable(False, False)

    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        recognition_window,
        bg="#192957",
        height=110
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    logo = tk.Label(
        header,
        text="DIGIT AI",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#192957"
    )
    logo.pack(
        side="left",
        padx=50,
        pady=30
    )

    # ========================================================
    # TITLE
    # ========================================================

    title = tk.Label(
        recognition_window,
        text="Handwritten Digit Recognition",
        font=("Arial", 28, "bold"),
        fg="#192957",
        bg="#f4f7fb"
    )
    title.pack(pady=(30, 5))

    subtitle = tk.Label(
        recognition_window,
        text="Draw a digit from 0 to 9 in the box below",
        font=("Arial", 13),
        fg="#6b7280",
        bg="#f4f7fb"
    )
    subtitle.pack(pady=(0, 12))

    # ========================================================
    # USER INFORMATION
    # ========================================================

    user_label = tk.Label(
        recognition_window,
        text=f"Logged-in User ID: {current_user_id}",
        font=("Arial", 10, "bold"),
        fg="#16A34A",
        bg="#f4f7fb"
    )
    user_label.pack(pady=(0, 8))

    # ========================================================
    # CANVAS FRAME
    # ========================================================

    canvas_frame = tk.Frame(
        recognition_window,
        bg="white",
        highlightbackground="#d9e0ec",
        highlightthickness=2
    )
    canvas_frame.pack()

    # ========================================================
    # DRAWING CANVAS
    # ========================================================

    canvas = tk.Canvas(
        canvas_frame,
        width=320,
        height=320,
        bg="black",
        cursor="cross",
        highlightthickness=0
    )
    canvas.pack()

    # ========================================================
    # PIL IMAGE
    # ========================================================

    drawing_image = Image.new(
        "L",
        (320, 320),
        0
    )

    drawing = ImageDraw.Draw(drawing_image)

    last_x = None
    last_y = None

    # ========================================================
    # DRAWING FUNCTIONS
    # ========================================================

    def start_draw(event):
        nonlocal last_x, last_y

        last_x = event.x
        last_y = event.y

        # Make a dot when mouse is clicked
        canvas.create_oval(
            event.x - 12,
            event.y - 12,
            event.x + 12,
            event.y + 12,
            fill="white",
            outline="white"
        )

        drawing.ellipse(
            (
                event.x - 12,
                event.y - 12,
                event.x + 12,
                event.y + 12
            ),
            fill=255
        )

    def draw(event):
        nonlocal last_x, last_y

        if last_x is not None and last_y is not None:

            # Tkinter canvas
            canvas.create_line(
                last_x,
                last_y,
                event.x,
                event.y,
                fill="white",
                width=24,
                capstyle=tk.ROUND,
                smooth=True
            )

            # PIL image
            drawing.line(
                [
                    (last_x, last_y),
                    (event.x, event.y)
                ],
                fill=255,
                width=24
            )

            # Round stroke end
            radius = 12

            drawing.ellipse(
                (
                    event.x - radius,
                    event.y - radius,
                    event.x + radius,
                    event.y + radius
                ),
                fill=255
            )

        last_x = event.x
        last_y = event.y

    def stop_draw(event):
        nonlocal last_x, last_y

        last_x = None
        last_y = None

    canvas.bind("<Button-1>", start_draw)
    canvas.bind("<B1-Motion>", draw)
    canvas.bind("<ButtonRelease-1>", stop_draw)

    # ========================================================
    # RESULT LABEL
    # ========================================================

    result_label = tk.Label(
        recognition_window,
        text="Draw a digit and click PREDICT",
        font=("Arial", 17, "bold"),
        fg="#6b7280",
        bg="#f4f7fb"
    )
    result_label.pack(pady=(15, 8))

    # ========================================================
    # LOAD CNN MODEL
    # ========================================================

    try:

        project_folder = os.path.dirname(
            os.path.abspath(__file__)
        )

        model_path = os.path.join(
            project_folder,
            "cnn_model.keras"
        )

        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"CNN model not found:\n{model_path}"
            )

        model = load_model(model_path)

        print("CNN model loaded successfully.")

    except Exception as e:

        messagebox.showerror(
            "Model Error",
            "Unable to load CNN model.\n\n"
            f"{e}"
        )

        recognition_window.destroy()
        return

    # ========================================================
    # PREPROCESS IMAGE
    # ========================================================

    def preprocess_digit():

        image = drawing_image.copy()

        pixels = np.array(image)

        # Find white pixels
        coordinates = np.argwhere(
            pixels > 30
        )

        # Nothing drawn
        if coordinates.size == 0:
            return None

        # Bounding box
        y_min, x_min = coordinates.min(axis=0)
        y_max, x_max = coordinates.max(axis=0)

        # Padding
        padding = 10

        x_min = max(
            0,
            x_min - padding
        )

        y_min = max(
            0,
            y_min - padding
        )

        x_max = min(
            319,
            x_max + padding
        )

        y_max = min(
            319,
            y_max + padding
        )

        # Crop
        cropped = image.crop(
            (
                x_min,
                y_min,
                x_max + 1,
                y_max + 1
            )
        )

        # Resize to fit 20x20
        cropped.thumbnail(
            (20, 20),
            Image.Resampling.LANCZOS
        )

        # Create MNIST-style image
        final_image = Image.new(
            "L",
            (28, 28),
            0
        )

        # Center digit
        paste_x = (
            28 - cropped.width
        ) // 2

        paste_y = (
            28 - cropped.height
        ) // 2

        final_image.paste(
            cropped,
            (
                paste_x,
                paste_y
            )
        )

        # Convert to NumPy
        image_array = np.array(
            final_image
        ).astype("float32")

        # Normalize
        image_array /= 255.0

        # CNN input
        image_array = image_array.reshape(
            1,
            28,
            28,
            1
        )

        return image_array

    # ========================================================
    # SAVE PREDICTION
    # ========================================================

    def save_prediction(
        predicted_digit,
        confidence
    ):

        connection = None
        cursor = None

        try:

            connection = get_connection()

            if connection is None:
                print("Database connection failed.")
                return False

            cursor = connection.cursor()

            # IMPORTANT:
            # Save prediction for CURRENT LOGGED-IN USER

            query = """
                INSERT INTO predictions
                (
                    user_id,
                    predicted_digit,
                    confidence,
                    model_name
                )
                VALUES (%s, %s, %s, %s)
            """

            values = (
                current_user_id,
                predicted_digit,
                confidence,
                "CNN"
            )

            cursor.execute(
                query,
                values
            )

            connection.commit()

            print(
                f"Prediction saved successfully."
            )

            print(
                "User ID:",
                current_user_id
            )

            print(
                "Predicted Digit:",
                predicted_digit
            )

            print(
                "Confidence:",
                f"{confidence:.2f}%"
            )

            return True

        except Exception as e:

            print("Database save failed:")
            print(e)

            return False

        finally:

            if cursor is not None:
                cursor.close()

            if connection is not None:
                connection.close()

    # ========================================================
    # PREDICT DIGIT
    # ========================================================

    def predict_digit():

        try:

            # Prepare image
            image_input = preprocess_digit()

            if image_input is None:

                messagebox.showwarning(
                    "No Digit",
                    "Please draw a digit first."
                )
                return

            # CNN prediction
            prediction = model.predict(
                image_input,
                verbose=0
            )

            # Predicted digit
            predicted_digit = int(
                np.argmax(
                    prediction[0]
                )
            )

            # Confidence
            confidence = float(
                np.max(
                    prediction[0]
                ) * 100
            )

            # Display result
            result_label.config(
                text=(
                    f"Predicted Digit: {predicted_digit}\n"
                    f"Confidence: {confidence:.2f}%"
                ),
                fg="#192957"
            )

            # Save for current user
            saved = save_prediction(
                predicted_digit,
                confidence
            )

            if saved:

                print(
                    f"Digit {predicted_digit} "
                    f"saved for User ID "
                    f"{current_user_id}."
                )

            else:

                messagebox.showwarning(
                    "Database Warning",
                    "Prediction was successful, "
                    "but it could not be saved "
                    "to the database."
                )

        except Exception as e:

            messagebox.showerror(
                "Prediction Error",
                "Unable to predict digit.\n\n"
                f"{e}"
            )

    # ========================================================
    # CLEAR CANVAS
    # ========================================================

    def clear_canvas():

        canvas.delete("all")

        drawing_image.paste(
            0,
            (
                0,
                0,
                320,
                320
            )
        )

        result_label.config(
            text="Draw a digit and click PREDICT",
            fg="#6b7280"
        )

    # ========================================================
    # BUTTON FRAME
    # ========================================================

    button_frame = tk.Frame(
        recognition_window,
        bg="#f4f7fb"
    )

    button_frame.pack(pady=10)

    # ========================================================
    # CLEAR BUTTON
    # ========================================================

    clear_button = tk.Button(
        button_frame,
        text="CLEAR",
        font=("Arial", 12, "bold"),
        fg="white",
        bg="#6c757d",
        activebackground="#5a6268",
        activeforeground="white",
        bd=0,
        cursor="hand2",
        width=16,
        height=2,
        command=clear_canvas
    )

    clear_button.pack(
        side="left",
        padx=10
    )

    # ========================================================
    # PREDICT BUTTON
    # ========================================================

    predict_button = tk.Button(
        button_frame,
        text="PREDICT",
        font=("Arial", 12, "bold"),
        fg="white",
        bg="#2864e8",
        activebackground="#1f55c7",
        activeforeground="white",
        bd=0,
        cursor="hand2",
        width=16,
        height=2,
        command=predict_digit
    )

    predict_button.pack(
        side="left",
        padx=10
    )

    # ========================================================
    # FOOTER
    # ========================================================

    footer = tk.Label(
        recognition_window,
        text=(
            "Handwritten Digit Recognition using "
            "Machine Learning & Deep Learning"
        ),
        font=("Arial", 9),
        fg="#6b7280",
        bg="#f4f7fb"
    )

    footer.pack(
        side="bottom",
        pady=8
    )

    # ========================================================
    # CLOSE WINDOW
    # ========================================================

    def close_recognition():
        recognition_window.destroy()

    recognition_window.protocol(
        "WM_DELETE_WINDOW",
        close_recognition
    )