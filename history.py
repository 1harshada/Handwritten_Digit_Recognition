# ============================================================
# DIGIT AI - Prediction History
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "DigitAI@123"
DB_NAME = "digit_ai"


def get_database_connection():
    try:
        return mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
    except mysql.connector.Error as e:
        messagebox.showerror(
            "Database Error",
            f"Unable to connect to database.\n\n{e}"
        )
        return None


def open_history(user_id=None):

    # History must always belong to the logged-in user.
    if user_id is None:
        messagebox.showerror(
            "Session Error",
            "No logged-in user found.\n\nPlease login again."
        )
        return

    history_window = tk.Toplevel()
    history_window.title("DIGIT AI - Prediction History")
    history_window.geometry("1100x750")
    history_window.configure(bg="#F5F7FA")

    header = tk.Frame(
        history_window,
        bg="#1D3163",
        height=120
    )
    header.pack(fill="x")
    header.pack_propagate(False)

    title = tk.Label(
        header,
        text="DIGIT AI",
        font=("Arial", 30, "bold"),
        fg="white",
        bg="#1D3163"
    )
    title.pack(side="left", padx=55, pady=35)

    main_frame = tk.Frame(
        history_window,
        bg="#F5F7FA"
    )
    main_frame.pack(
        fill="both",
        expand=True,
        padx=40,
        pady=25
    )

    page_title = tk.Label(
        main_frame,
        text="Prediction History",
        font=("Arial", 28, "bold"),
        fg="#1D3163",
        bg="#F5F7FA"
    )
    page_title.pack(pady=(10, 5))

    subtitle = tk.Label(
        main_frame,
        text="Your previous handwritten digit predictions",
        font=("Arial", 14),
        fg="#777777",
        bg="#F5F7FA"
    )
    subtitle.pack(pady=(0, 25))

    table_frame = tk.Frame(
        main_frame,
        bg="white",
        bd=1,
        relief="solid"
    )
    table_frame.pack(fill="both", expand=True)

    vertical_scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical"
    )
    vertical_scrollbar.pack(side="right", fill="y")

    horizontal_scrollbar = ttk.Scrollbar(
        table_frame,
        orient="horizontal"
    )
    horizontal_scrollbar.pack(side="bottom", fill="x")

    # "no" is only a display serial number.
    # It is NOT the database prediction ID.
    columns = (
        "no",
        "predicted_digit",
        "confidence",
        "model",
        "date_time"
    )

    history_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        yscrollcommand=vertical_scrollbar.set,
        xscrollcommand=horizontal_scrollbar.set
    )

    vertical_scrollbar.config(command=history_table.yview)
    horizontal_scrollbar.config(command=history_table.xview)

    history_table.heading("no", text="No.")
    history_table.heading("predicted_digit", text="Predicted Digit")
    history_table.heading("confidence", text="Confidence")
    history_table.heading("model", text="Model")
    history_table.heading("date_time", text="Date & Time")

    history_table.column("no", width=100, anchor="center")
    history_table.column("predicted_digit", width=220, anchor="center")
    history_table.column("confidence", width=220, anchor="center")
    history_table.column("model", width=180, anchor="center")
    history_table.column("date_time", width=300, anchor="center")

    style = ttk.Style()

    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure(
        "Treeview",
        background="white",
        foreground="#222222",
        rowheight=35,
        font=("Arial", 12)
    )

    style.configure(
        "Treeview.Heading",
        background="#FFFFFF",
        foreground="#222222",
        font=("Arial", 12, "bold"),
        relief="flat"
    )

    style.map(
        "Treeview",
        background=[("selected", "#DCE6F8")],
        foreground=[("selected", "#1D3163")]
    )

    history_table.pack(fill="both", expand=True)

    connection = get_database_connection()

    if connection is None:
        history_window.destroy()
        return

    cursor = None

    try:
        cursor = connection.cursor()

        # IMPORTANT:
        # Only the logged-in user's predictions are loaded.
        # The database primary-key ID is intentionally not displayed.
        query = """
            SELECT
                predicted_digit,
                confidence,
                model_name,
                created_at
            FROM predictions
            WHERE user_id = %s
            ORDER BY id ASC
        """

        cursor.execute(query, (user_id,))
        records = cursor.fetchall()

        for display_number, record in enumerate(records, start=1):

            predicted_digit = record[0]
            confidence = record[1]
            model_name = record[2]
            created_at = record[3]

            try:
                confidence_text = f"{float(confidence):.2f}%"
            except Exception:
                confidence_text = str(confidence)

            if created_at is not None:
                try:
                    date_time_text = created_at.strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                except Exception:
                    date_time_text = str(created_at)
            else:
                date_time_text = ""

            history_table.insert(
                "",
                "end",
                values=(
                    display_number,
                    predicted_digit,
                    confidence_text,
                    model_name,
                    date_time_text
                )
            )

        if not records:
            history_table.insert(
                "",
                "end",
                values=("-", "No predictions yet", "-", "-", "-")
            )

    except mysql.connector.Error as e:
        messagebox.showerror(
            "History Error",
            f"Unable to load prediction history.\n\n{e}"
        )

    except Exception as e:
        messagebox.showerror(
            "History Error",
            f"An unexpected error occurred.\n\n{e}"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if connection.is_connected():
            connection.close()

    footer = tk.Label(
        history_window,
        text="Handwritten Digit Recognition using Machine Learning & Deep Learning",
        font=("Arial", 10),
        fg="#777777",
        bg="#F5F7FA"
    )
    footer.pack(pady=(0, 15))


if __name__ == "__main__":
    # For testing only. Change 4 to an existing user ID.
    open_history(user_id=4)
    tk.mainloop()