import tkinter as tk


# ============================================================
# COLORS
# ============================================================

NAVY = "#192957"
BLUE = "#2864E8"
PURPLE = "#7C3AED"
GREEN = "#16A34A"
LIGHT_BG = "#F4F7FB"
WHITE = "#FFFFFF"
TEXT = "#192957"
GRAY = "#6B7280"
LIGHT_BLUE = "#EFF6FF"
LIGHT_PURPLE = "#F5F3FF"
LIGHT_GREEN = "#F0FDF4"
BORDER = "#D9E0EC"


# ============================================================
# OPEN ABOUT PAGE
# ============================================================

def open_about(parent=None):

    about_window = tk.Toplevel(parent)

    about_window.title("DIGIT AI - About Project")

    about_window.geometry("1100x750")

    about_window.configure(
        bg=LIGHT_BG
    )

    about_window.resizable(
        False,
        False
    )


    # ========================================================
    # HEADER
    # ========================================================

    header = tk.Frame(
        about_window,
        bg=NAVY,
        height=90
    )

    header.pack(
        fill="x"
    )

    header.pack_propagate(False)


    # Logo

    logo = tk.Label(
        header,
        text="DIGIT AI",
        font=("Arial", 28, "bold"),
        fg=WHITE,
        bg=NAVY
    )

    logo.pack(
        side="left",
        padx=45,
        pady=25
    )


    # Header subtitle

    separator = tk.Label(
        header,
        text="|",
        font=("Arial", 22),
        fg="#CBD5E1",
        bg=NAVY
    )

    separator.pack(
        side="left"
    )


    header_title = tk.Label(
        header,
        text="ABOUT PROJECT",
        font=("Arial", 12, "bold"),
        fg="#DCE7FF",
        bg=NAVY
    )

    header_title.pack(
        side="left",
        padx=15
    )


    # ========================================================
    # SCROLLABLE CONTENT
    # ========================================================

    canvas = tk.Canvas(
        about_window,
        bg=LIGHT_BG,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        about_window,
        orient="vertical",
        command=canvas.yview
    )

    canvas.configure(
        yscrollcommand=scrollbar.set
    )

    scrollbar.pack(
        side="right",
        fill="y"
    )

    canvas.pack(
        side="left",
        fill="both",
        expand=True
    )


    content = tk.Frame(
        canvas,
        bg=LIGHT_BG
    )

    canvas_window = canvas.create_window(
        (0, 0),
        window=content,
        anchor="nw"
    )


    def configure_scroll(event):

        canvas.configure(
            scrollregion=canvas.bbox("all")
        )

        canvas.itemconfig(
            canvas_window,
            width=event.width
        )


    content.bind(
        "<Configure>",
        configure_scroll
    )

    canvas.bind(
        "<Configure>",
        configure_scroll
    )


    # ========================================================
    # PROJECT TITLE
    # ========================================================

    title = tk.Label(
        content,
        text="Handwritten Digit Recognition",
        font=("Arial", 28, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    title.pack(
        pady=(35, 5)
    )


    subtitle = tk.Label(
        content,
        text="AI-Based Handwritten Digit Recognition System",
        font=("Arial", 14),
        fg=GRAY,
        bg=LIGHT_BG
    )

    subtitle.pack(
        pady=(0, 30)
    )


    # ========================================================
    # INTRODUCTION CARD
    # ========================================================

    intro_card = tk.Frame(
        content,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    intro_card.pack(
        padx=55,
        fill="x"
    )


    intro_top = tk.Frame(
        intro_card,
        bg=BLUE,
        height=6
    )

    intro_top.pack(
        fill="x"
    )


    intro_title = tk.Label(
        intro_card,
        text="About DIGIT AI",
        font=("Arial", 19, "bold"),
        fg=NAVY,
        bg=WHITE
    )

    intro_title.pack(
        pady=(20, 10)
    )


    intro_text = tk.Label(
        intro_card,
        text=(
            "DIGIT AI is a handwritten digit recognition system "
            "that uses Artificial Intelligence and Deep Learning "
            "to identify handwritten digits from 0 to 9.\n\n"
            "The user can draw a digit on the digital canvas and "
            "the trained Convolutional Neural Network (CNN) model "
            "processes the image and predicts the most likely digit "
            "along with its confidence score."
        ),
        font=("Arial", 11),
        fg=GRAY,
        bg=WHITE,
        justify="left",
        wraplength=900
    )

    intro_text.pack(
        padx=30,
        pady=(0, 25)
    )


    # ========================================================
    # OBJECTIVE
    # ========================================================

    objective_card = tk.Frame(
        content,
        bg=LIGHT_BLUE,
        highlightbackground="#BFDBFE",
        highlightthickness=1
    )

    objective_card.pack(
        padx=55,
        pady=20,
        fill="x"
    )


    objective_title = tk.Label(
        objective_card,
        text="Project Objective",
        font=("Arial", 18, "bold"),
        fg=NAVY,
        bg=LIGHT_BLUE
    )

    objective_title.pack(
        pady=(20, 10)
    )


    objective_text = tk.Label(
        objective_card,
        text=(
            "The main objective of DIGIT AI is to provide an easy-to-use "
            "AI application capable of recognizing handwritten numerical "
            "digits accurately. The system combines image processing, "
            "machine learning, deep learning and database technologies "
            "to provide a complete digit recognition experience."
        ),
        font=("Arial", 11),
        fg=GRAY,
        bg=LIGHT_BLUE,
        justify="left",
        wraplength=900
    )

    objective_text.pack(
        padx=30,
        pady=(0, 25)
    )


    # ========================================================
    # HOW IT WORKS
    # ========================================================

    workflow_title = tk.Label(
        content,
        text="How DIGIT AI Works",
        font=("Arial", 21, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    workflow_title.pack(
        pady=(10, 20)
    )


    workflow_frame = tk.Frame(
        content,
        bg=LIGHT_BG
    )

    workflow_frame.pack(
        padx=45
    )


    steps = [
        (
            "1",
            "Draw Digit",
            "User draws a handwritten digit "
            "from 0 to 9."
        ),
        (
            "2",
            "Image Processing",
            "The input image is prepared "
            "for the trained model."
        ),
        (
            "3",
            "CNN Prediction",
            "The CNN model analyzes the "
            "handwritten digit."
        ),
        (
            "4",
            "Result",
            "The predicted digit and "
            "confidence are displayed."
        )
    ]


    for index, (number, step_title, step_text) in enumerate(steps):

        card = tk.Frame(
            workflow_frame,
            bg=WHITE,
            width=220,
            height=160,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=index,
            padx=8
        )

        card.pack_propagate(False)


        number_label = tk.Label(
            card,
            text=number,
            font=("Arial", 18, "bold"),
            fg=WHITE,
            bg=BLUE,
            width=3,
            height=1
        )

        number_label.pack(
            pady=(18, 8)
        )


        step_label = tk.Label(
            card,
            text=step_title,
            font=("Arial", 13, "bold"),
            fg=NAVY,
            bg=WHITE
        )

        step_label.pack(
            pady=3
        )


        step_description = tk.Label(
            card,
            text=step_text,
            font=("Arial", 9),
            fg=GRAY,
            bg=WHITE,
            justify="center",
            wraplength=190
        )

        step_description.pack(
            pady=5
        )


    # ========================================================
    # TECHNOLOGIES
    # ========================================================

    tech_title = tk.Label(
        content,
        text="Technologies Used",
        font=("Arial", 21, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    tech_title.pack(
        pady=(35, 20)
    )


    tech_frame = tk.Frame(
        content,
        bg=LIGHT_BG
    )

    tech_frame.pack(
        padx=55
    )


    technologies = [
        ("Python", "Programming Language"),
        ("TensorFlow", "Deep Learning Framework"),
        ("CNN", "Image Classification Model"),
        ("MNIST", "Handwritten Digit Dataset"),
        ("Tkinter", "Graphical User Interface"),
        ("MySQL", "Database Management"),
    ]


    for index, (technology, description) in enumerate(technologies):

        row = index // 3
        column = index % 3


        tech_card = tk.Frame(
            tech_frame,
            bg=WHITE,
            width=300,
            height=100,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        tech_card.grid(
            row=row,
            column=column,
            padx=8,
            pady=8
        )

        tech_card.pack_propagate(False)


        tech_name = tk.Label(
            tech_card,
            text=technology,
            font=("Arial", 15, "bold"),
            fg=PURPLE,
            bg=WHITE
        )

        tech_name.pack(
            pady=(18, 5)
        )


        tech_description = tk.Label(
            tech_card,
            text=description,
            font=("Arial", 9),
            fg=GRAY,
            bg=WHITE
        )

        tech_description.pack()


    # ========================================================
    # KEY FEATURES
    # ========================================================

    feature_title = tk.Label(
        content,
        text="Key Features",
        font=("Arial", 21, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    feature_title.pack(
        pady=(35, 20)
    )


    feature_card = tk.Frame(
        content,
        bg=LIGHT_GREEN,
        highlightbackground="#BBF7D0",
        highlightthickness=1
    )

    feature_card.pack(
        padx=55,
        fill="x"
    )


    features = (
        "✓ User Login and Authentication\n"
        "✓ Interactive Handwritten Digit Drawing Canvas\n"
        "✓ CNN-Based Digit Recognition\n"
        "✓ Prediction Confidence Score\n"
        "✓ Prediction History\n"
        "✓ User-Specific Prediction Records\n"
        "✓ MySQL Database Integration\n"
        "✓ Professional Graphical User Interface"
    )


    feature_text = tk.Label(
        feature_card,
        text=features,
        font=("Arial", 11),
        fg="#166534",
        bg=LIGHT_GREEN,
        justify="left"
    )

    feature_text.pack(
        padx=35,
        pady=25
    )


    # ========================================================
    # DATABASE
    # ========================================================

    database_title = tk.Label(
        content,
        text="Database & Prediction History",
        font=("Arial", 21, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    database_title.pack(
        pady=(35, 15)
    )


    database_text = tk.Label(
        content,
        text=(
            "DIGIT AI stores prediction information in a MySQL database. "
            "Each prediction can contain the user ID, predicted digit, "
            "confidence score, model name and prediction date and time.\n\n"
            "This allows users to view their previous predictions through "
            "the Prediction History section."
        ),
        font=("Arial", 11),
        fg=GRAY,
        bg=LIGHT_BG,
        justify="left",
        wraplength=900
    )

    database_text.pack(
        padx=70,
        pady=(0, 20)
    )


    # ========================================================
    # FUTURE SCOPE
    # ========================================================

    future_card = tk.Frame(
        content,
        bg=LIGHT_PURPLE,
        highlightbackground="#DDD6FE",
        highlightthickness=1
    )

    future_card.pack(
        padx=55,
        pady=10,
        fill="x"
    )


    future_title = tk.Label(
        future_card,
        text="Future Scope",
        font=("Arial", 18, "bold"),
        fg=PURPLE,
        bg=LIGHT_PURPLE
    )

    future_title.pack(
        pady=(20, 10)
    )


    future_text = tk.Label(
        future_card,
        text=(
            "The project can be further enhanced by supporting handwritten "
            "letters, words and mathematical symbols. It can also be "
            "extended to mobile and web platforms, improved with larger "
            "datasets and enhanced deep learning models."
        ),
        font=("Arial", 11),
        fg=GRAY,
        bg=LIGHT_PURPLE,
        justify="left",
        wraplength=900
    )

    future_text.pack(
        padx=30,
        pady=(0, 25)
    )


    # ========================================================
    # PROJECT SUMMARY
    # ========================================================

    summary_title = tk.Label(
        content,
        text="Project Summary",
        font=("Arial", 21, "bold"),
        fg=NAVY,
        bg=LIGHT_BG
    )

    summary_title.pack(
        pady=(30, 15)
    )


    summary_text = tk.Label(
        content,
        text=(
            "DIGIT AI demonstrates how Artificial Intelligence and "
            "Deep Learning can be applied to handwritten digit "
            "recognition. The system provides an interactive interface "
            "for drawing digits, predicting them using a CNN model, "
            "displaying confidence and maintaining prediction history."
        ),
        font=("Arial", 11),
        fg=GRAY,
        bg=LIGHT_BG,
        justify="center",
        wraplength=900
    )

    summary_text.pack(
        padx=70,
        pady=(0, 30)
    )


    # ========================================================
    # CLOSE BUTTON
    # ========================================================

    close_button = tk.Button(
        content,
        text="BACK TO DASHBOARD",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=NAVY,
        activebackground="#101B3D",
        activeforeground=WHITE,
        bd=0,
        cursor="hand2",
        width=25,
        height=2,
        command=about_window.destroy
    )

    close_button.pack(
        pady=(5, 35)
    )


    # ========================================================
    # MOUSE WHEEL SCROLLING
    # ========================================================

    def mouse_scroll(event):

        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )


    canvas.bind_all(
        "<MouseWheel>",
        mouse_scroll
    )


    # ========================================================
    # CENTER WINDOW
    # ========================================================

    about_window.update_idletasks()

    screen_width = about_window.winfo_screenwidth()

    screen_height = about_window.winfo_screenheight()

    window_width = 1100

    window_height = 750

    x = int(
        (screen_width - window_width) / 2
    )

    y = int(
        (screen_height - window_height) / 2
    )

    about_window.geometry(
        f"{window_width}x{window_height}+{x}+{y}"
    )


    # Keep About window in front

    about_window.transient(parent)

    about_window.grab_set()


# ============================================================
# TEST MODE
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    root.withdraw()

    open_about(root)

    root.mainloop()