import tkinter as tk
from tkinter import messagebox
import sys
import subprocess
import os

from database import get_connection
from recognition import open_recognition
from history import open_history

try:
    from about import open_about
except ImportError:
    open_about = None

# ============================================================
# DIGIT AI - USER DASHBOARD
# ============================================================

CURRENT_USER_ID = None

if len(sys.argv) > 1:
    try:
        CURRENT_USER_ID = int(sys.argv[1])
    except (ValueError, TypeError):
        CURRENT_USER_ID = None

NAVY = "#192957"
BLUE = "#2864E8"
BLUE_DARK = "#1F55C7"
GREEN = "#16A34A"
GREEN_DARK = "#15803D"
PURPLE = "#7C3AED"
PURPLE_DARK = "#6D28D9"
RED = "#DC3545"
RED_DARK = "#B02A37"
WHITE = "#FFFFFF"
BACKGROUND = "#F4F7FB"
TEXT_DARK = "#192957"
TEXT_GREY = "#64748B"
BORDER = "#D9E0EC"
LIGHT_BLUE = "#EEF4FF"
LIGHT_GREEN = "#ECFDF3"
LIGHT_PURPLE = "#F5F0FF"


def get_dashboard_statistics():
    connection = None
    cursor = None

    statistics = {
        "total_predictions": 0,
        "average_confidence": 0.0,
        "model_name": "CNN"
    }

    try:
        connection = get_connection()
        if connection is None:
            return statistics

        cursor = connection.cursor()

        # --------------------------------------------------------
        # TOTAL PREDICTIONS FOR CURRENT USER ONLY
        # --------------------------------------------------------
        if CURRENT_USER_ID is not None:
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM predictions
                WHERE user_id = %s
                """,
                (CURRENT_USER_ID,)
            )
            result = cursor.fetchone()

            if result:
                statistics["total_predictions"] = int(result[0])
        else:
            # No logged-in user = no user statistics.
            return statistics

        # User dashboard statistics are for the CURRENT USER.
        if CURRENT_USER_ID is not None:
            cursor.execute(
                """
                SELECT AVG(confidence)
                FROM predictions
                WHERE user_id = %s
                """,
                (CURRENT_USER_ID,)
            )
            result = cursor.fetchone()
        else:
            result = None

        if result and result[0] is not None:
            statistics["average_confidence"] = float(result[0])

        if CURRENT_USER_ID is not None:
            cursor.execute(
                """
                SELECT model_name
                FROM predictions
                WHERE user_id = %s
                ORDER BY id DESC
                LIMIT 1
                """,
                (CURRENT_USER_ID,)
            )
        else:
            cursor.execute(
                """
                SELECT model_name
                FROM predictions
                ORDER BY id DESC
                LIMIT 1
                """
            )

        result = cursor.fetchone()

        if result and result[0]:
            statistics["model_name"] = str(result[0])

        return statistics

    except Exception as e:
        print("Dashboard Database Error:", e)
        return statistics

    finally:
        try:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
        except Exception:
            pass


def get_current_user_name():
    if CURRENT_USER_ID is None:
        return "User"

    connection = None
    cursor = None

    try:
        connection = get_connection()
        if connection is None:
            return "User"

        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT full_name
            FROM users
            WHERE id = %s
            """,
            (CURRENT_USER_ID,)
        )

        result = cursor.fetchone()

        if result and result[0]:
            return str(result[0])

        return "User"

    except Exception as e:
        print("User Information Error:", e)
        return "User"

    finally:
        try:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
        except Exception:
            pass


def open_digit_recognition():
    try:
        if CURRENT_USER_ID is None:
            messagebox.showerror(
                "Session Error",
                "No logged-in user found. Please login again."
            )
            return

        # recognition.py requires the logged-in user's ID.
        open_recognition(CURRENT_USER_ID)

    except Exception as e:
        messagebox.showerror(
            "Recognition Error",
            f"Unable to open Digit Recognition.\n\n{e}"
        )


def open_prediction_history():
    try:
        if CURRENT_USER_ID is None:
            messagebox.showerror(
                "Session Error",
                "No logged-in user found."
            )
            return

        open_history(CURRENT_USER_ID)

    except Exception as e:
        messagebox.showerror(
            "History Error",
            f"Unable to open Prediction History.\n\n{e}"
        )


def open_about_project():
    try:
        if open_about is not None:
            open_about()
        else:
            messagebox.showinfo(
                "About DIGIT AI",
                "DIGIT AI\n\n"
                "Handwritten Digit Recognition System\n\n"
                "This project recognizes handwritten digits "
                "from 0 to 9 using Artificial Intelligence "
                "and Deep Learning.\n\n"
                "Technologies Used:\n"
                "• Python\n"
                "• Machine Learning\n"
                "• Deep Learning\n"
                "• CNN\n"
                "• TensorFlow\n"
                "• MNIST Dataset\n"
                "• MySQL"
            )
    except Exception as e:
        messagebox.showerror(
            "About Project Error",
            f"Unable to open About Project.\n\n{e}"
        )


def logout():
    result = messagebox.askyesno(
        "Logout",
        "Are you sure you want to logout?"
    )

    if not result:
        return

    try:
        login_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "login.py"
        )
        subprocess.Popen(
            [sys.executable, login_path],
            cwd=os.path.dirname(login_path)
        )
        dashboard_window.destroy()

    except Exception as e:
        messagebox.showerror(
            "Logout Error",
            f"Unable to open Login page.\n\n{e}"
        )


def refresh_statistics():
    statistics = get_dashboard_statistics()

    total_predictions_value.config(
        text=str(statistics["total_predictions"])
    )

    average_confidence_value.config(
        text=f'{statistics["average_confidence"]:.2f}%'
    )

    model_value.config(
        text=str(statistics["model_name"])
    )

    user_id_value.config(
        text=f"User ID: {CURRENT_USER_ID}"
        if CURRENT_USER_ID is not None
        else "User ID: --"
    )

    logged_user_label.config(
        text=f"Logged in as: {get_current_user_name()}"
    )

    dashboard_window.after(3000, refresh_statistics)


dashboard_window = tk.Tk()
dashboard_window.title("DIGIT AI - User Dashboard")
dashboard_window.geometry("1200x760")
dashboard_window.configure(bg=BACKGROUND)
dashboard_window.resizable(False, False)

header = tk.Frame(
    dashboard_window,
    bg=NAVY,
    height=105
)
header.pack(fill="x")
header.pack_propagate(False)

header_left = tk.Frame(header, bg=NAVY)
header_left.pack(side="left", padx=50)

tk.Label(
    header_left,
    text="DIGIT AI",
    font=("Arial", 30, "bold"),
    fg=WHITE,
    bg=NAVY
).pack(side="left")

tk.Label(
    header_left,
    text="|",
    font=("Arial", 23),
    fg="#B8C5E5",
    bg=NAVY
).pack(side="left", padx=14)

tk.Label(
    header_left,
    text="AI DIGIT RECOGNITION",
    font=("Arial", 12, "bold"),
    fg="#E0E7FF",
    bg=NAVY
).pack(side="left")

header_right = tk.Frame(header, bg=NAVY)
header_right.pack(side="right", padx=50)

user_id_value = tk.Label(
    header_right,
    text="User ID: --",
    font=("Arial", 11),
    fg="#E5E7EB",
    bg=NAVY
)
user_id_value.pack(side="left", padx=(0, 28))

tk.Button(
    header_right,
    text="LOGOUT",
    font=("Arial", 10, "bold"),
    fg=WHITE,
    bg=RED,
    activebackground=RED_DARK,
    activeforeground=WHITE,
    bd=0,
    cursor="hand2",
    width=12,
    height=2,
    command=logout
).pack(side="left")

main_frame = tk.Frame(
    dashboard_window,
    bg=BACKGROUND
)
main_frame.pack(fill="both", expand=True)

tk.Label(
    main_frame,
    text="Welcome to DIGIT AI",
    font=("Arial", 31, "bold"),
    fg=TEXT_DARK,
    bg=BACKGROUND
).pack(pady=(30, 4))

tk.Label(
    main_frame,
    text="Your intelligent handwritten digit recognition platform",
    font=("Arial", 14),
    fg=TEXT_GREY,
    bg=BACKGROUND
).pack(pady=(0, 25))

cards_frame = tk.Frame(main_frame, bg=BACKGROUND)
cards_frame.pack(fill="x", padx=70)

for i in range(3):
    cards_frame.columnconfigure(i, weight=1)


def create_feature_card(
    parent,
    title,
    description,
    button_text,
    button_color,
    active_color,
    command,
    column
):
    card = tk.Frame(
        parent,
        bg=WHITE,
        height=220,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    card.grid(
        row=0,
        column=column,
        padx=12,
        sticky="ew"
    )
    card.grid_propagate(False)

    tk.Frame(
        card,
        bg=button_color,
        height=7
    ).pack(fill="x")

    tk.Label(
        card,
        text=title,
        font=("Arial", 18, "bold"),
        fg=TEXT_DARK,
        bg=WHITE
    ).pack(pady=(25, 8))

    tk.Label(
        card,
        text=description,
        font=("Arial", 11),
        fg=TEXT_GREY,
        bg=WHITE,
        justify="center"
    ).pack(pady=2)

    tk.Button(
        card,
        text=button_text,
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=button_color,
        activebackground=active_color,
        activeforeground=WHITE,
        bd=0,
        cursor="hand2",
        height=2,
        command=command
    ).pack(fill="x", padx=25, pady=20)


create_feature_card(
    cards_frame,
    "Digit Recognition",
    "Draw a handwritten digit and\nlet the CNN model recognize it.",
    "START RECOGNITION",
    BLUE,
    BLUE_DARK,
    open_digit_recognition,
    0
)

create_feature_card(
    cards_frame,
    "Prediction History",
    "View your previous digit\npredictions and confidence.",
    "VIEW HISTORY",
    GREEN,
    GREEN_DARK,
    open_prediction_history,
    1
)

create_feature_card(
    cards_frame,
    "About DIGIT AI",
    "Learn about the project,\nAI models and technologies.",
    "ABOUT PROJECT",
    PURPLE,
    PURPLE_DARK,
    open_about_project,
    2
)

tk.Label(
    main_frame,
    text="System Overview",
    font=("Arial", 22, "bold"),
    fg=TEXT_DARK,
    bg=BACKGROUND
).pack(pady=(24, 12))

statistics_frame = tk.Frame(main_frame, bg=BACKGROUND)
statistics_frame.pack(fill="x", padx=110)

for i in range(3):
    statistics_frame.columnconfigure(i, weight=1)


def create_stat_card(
    parent,
    title,
    subtitle_text,
    background_color,
    column
):
    card = tk.Frame(
        parent,
        bg=background_color,
        height=145,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    card.grid(
        row=0,
        column=column,
        padx=12,
        sticky="ew"
    )
    card.grid_propagate(False)

    value_label = tk.Label(
        card,
        text="0",
        font=("Arial", 27, "bold"),
        fg=TEXT_DARK,
        bg=background_color
    )
    value_label.pack(pady=(16, 2))

    tk.Label(
        card,
        text=title,
        font=("Arial", 10, "bold"),
        fg=TEXT_DARK,
        bg=background_color
    ).pack()

    tk.Label(
        card,
        text=subtitle_text,
        font=("Arial", 8),
        fg=TEXT_GREY,
        bg=background_color
    ).pack(pady=(5, 0))

    return value_label


total_predictions_value = create_stat_card(
    statistics_frame,
    "TOTAL PREDICTIONS",
    "Predictions stored in database",
    LIGHT_BLUE,
    0
)

average_confidence_value = create_stat_card(
    statistics_frame,
    "AVERAGE CONFIDENCE",
    "Your prediction confidence",
    LIGHT_GREEN,
    1
)

model_value = create_stat_card(
    statistics_frame,
    "AI MODEL",
    "Deep Learning recognition",
    LIGHT_PURPLE,
    2
)

login_info_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    height=48,
    highlightbackground=BORDER,
    highlightthickness=1
)
login_info_frame.pack(
    fill="x",
    padx=260,
    pady=(20, 8)
)
login_info_frame.pack_propagate(False)

logged_user_label = tk.Label(
    login_info_frame,
    text="Logged in as: User",
    font=("Arial", 10, "bold"),
    fg=GREEN,
    bg=WHITE
)
logged_user_label.pack(pady=13)

tk.Label(
    dashboard_window,
    text="Handwritten Digit Recognition using Machine Learning & Deep Learning",
    font=("Arial", 8),
    fg=TEXT_GREY,
    bg=BACKGROUND
).pack(side="bottom", pady=8)

refresh_statistics()
dashboard_window.mainloop()