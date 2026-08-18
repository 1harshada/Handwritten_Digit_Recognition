# ============================================================
# DIGIT AI - PROFESSIONAL HOME PAGE
# Handwritten Digit Recognition System
# ============================================================

import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os


# ============================================================
# COLOR THEME
# ============================================================

BG = "#F5F7FB"
NAV = "#14245A"
NAV_DARK = "#0B1638"

PRIMARY = "#2563EB"
PRIMARY_HOVER = "#1D4ED8"

TEXT = "#172554"
TEXT_SECONDARY = "#475569"
MUTED = "#64748B"

WHITE = "#FFFFFF"
BORDER = "#DCE3EF"

BLUE_LIGHT = "#EFF6FF"
PURPLE_LIGHT = "#F5F3FF"
GREEN_LIGHT = "#F0FDF4"

DARK = "#0F172A"


# ============================================================
# MODULE CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# If your login file has another name, change ONLY this line.
LOGIN_FILE = "login.py"


# ============================================================
# OPEN LOGIN MODULE
# ============================================================

def open_login():

    login_path = os.path.join(BASE_DIR, LOGIN_FILE)

    if not os.path.exists(login_path):

        messagebox.showerror(
            "Login Module Not Found",
            "The Login page could not be opened.\n\n"
            f"Expected file:\n{LOGIN_FILE}\n\n"
            "Make sure login.py is in the same folder as home.py."
        )

        return

    try:

        subprocess.Popen(
            [sys.executable, login_path],
            cwd=BASE_DIR
        )

    except Exception as e:

        messagebox.showerror(
            "Login Error",
            f"Unable to open Login page.\n\n{e}"
        )


# ============================================================
# GET STARTED
# ============================================================

def get_started():

    # Home → Login
    # Login → User/Admin Dashboard
    open_login()


# ============================================================
# ABOUT
# ============================================================

def show_about():

    messagebox.showinfo(
        "About DIGIT AI",

        "DIGIT AI\n\n"

        "AI-Based Handwritten Digit Recognition System\n\n"

        "DIGIT AI uses Machine Learning and Deep Learning "
        "techniques to recognize handwritten digits from 0 to 9.\n\n"

        "The system uses the MNIST dataset and a "
        "Convolutional Neural Network (CNN) model "
        "for handwritten digit classification.\n\n"

        "Users can draw a digit, receive a prediction, "
        "view confidence and check prediction history."
    )


# ============================================================
# HOVER EFFECT
# ============================================================

def add_hover(button, normal_color, hover_color):

    button.bind(
        "<Enter>",
        lambda event: button.configure(bg=hover_color)
    )

    button.bind(
        "<Leave>",
        lambda event: button.configure(bg=normal_color)
    )


# ============================================================
# SCROLL
# ============================================================

def scroll_top(canvas):

    canvas.yview_moveto(0)


# ============================================================
# CREATE HOME PAGE
# ============================================================

def create_home_page():

    root = tk.Tk()

    root.title(
        "DIGIT AI - Handwritten Digit Recognition System"
    )

    root.geometry("1250x820")

    root.minsize(
        950,
        650
    )

    root.configure(
        bg=BG
    )


    # ========================================================
    # SCROLLABLE MAIN AREA
    # ========================================================

    canvas = tk.Canvas(
        root,
        bg=BG,
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        root,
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
        bg=BG
    )

    canvas_window = canvas.create_window(
        (0, 0),
        window=content,
        anchor="nw"
    )


    def update_scroll(event=None):

        canvas.configure(
            scrollregion=canvas.bbox("all")
        )


    def resize_content(event):

        canvas.itemconfig(
            canvas_window,
            width=event.width
        )


    content.bind(
        "<Configure>",
        update_scroll
    )

    canvas.bind(
        "<Configure>",
        resize_content
    )


    # ========================================================
    # NAVIGATION BAR
    # ========================================================

    navbar = tk.Frame(
        content,
        bg=NAV,
        height=78
    )

    navbar.pack(
        fill="x"
    )

    navbar.grid_columnconfigure(
        1,
        weight=1
    )


    # LOGO

    logo = tk.Label(
        navbar,
        text="DIGIT AI",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=NAV
    )

    logo.grid(
        row=0,
        column=0,
        padx=(40, 20),
        pady=19
    )


    # NAVIGATION LINKS

    nav_frame = tk.Frame(
        navbar,
        bg=NAV
    )

    nav_frame.grid(
        row=0,
        column=1,
        sticky="e"
    )


    # HOME

    home_button = tk.Button(
        nav_frame,
        text="Home",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=NAV,
        activebackground=NAV,
        activeforeground=WHITE,
        bd=0,
        cursor="hand2",
        command=lambda: scroll_top(canvas)
    )

    home_button.pack(
        side="left",
        padx=12
    )


    # ABOUT

    about_button = tk.Button(
        nav_frame,
        text="About",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=NAV,
        activebackground=NAV,
        activeforeground=WHITE,
        bd=0,
        cursor="hand2",
        command=show_about
    )

    about_button.pack(
        side="left",
        padx=12
    )


    # LOGIN

    login_button = tk.Button(
        navbar,
        text="LOGIN",
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=NAV,
        activebackground="#E2E8F0",
        activeforeground=NAV,
        width=11,
        height=1,
        bd=0,
        cursor="hand2",
        command=open_login
    )

    login_button.grid(
        row=0,
        column=2,
        padx=(20, 40),
        pady=19
    )

    add_hover(
        login_button,
        WHITE,
        "#E2E8F0"
    )


    # ========================================================
    # HERO SECTION
    # ========================================================

    hero = tk.Frame(
        content,
        bg=BG
    )

    hero.pack(
        fill="x",
        padx=65,
        pady=(60, 50)
    )

    hero.grid_columnconfigure(
        0,
        weight=3
    )

    hero.grid_columnconfigure(
        1,
        weight=2
    )


    # --------------------------------------------------------
    # HERO LEFT
    # --------------------------------------------------------

    hero_left = tk.Frame(
        hero,
        bg=BG
    )

    hero_left.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=(0, 35)
    )


    tk.Label(
        hero_left,
        text="AI-POWERED HANDWRITING ANALYSIS",
        font=("Arial", 11, "bold"),
        fg=PRIMARY,
        bg=BG
    ).pack(
        anchor="w",
        pady=(5, 15)
    )


    tk.Label(
        hero_left,
        text="HANDWRITTEN DIGIT\nRECOGNITION",
        font=("Arial", 38, "bold"),
        fg=TEXT,
        bg=BG,
        justify="left"
    ).pack(
        anchor="w"
    )


    tk.Label(
        hero_left,
        text="Using Machine Learning & Deep Learning",
        font=("Arial", 17, "bold"),
        fg=TEXT_SECONDARY,
        bg=BG
    ).pack(
        anchor="w",
        pady=(18, 12)
    )


    tk.Label(
        hero_left,
        text=(
            "Transform handwritten digits into intelligent "
            "predictions using Machine Learning algorithms "
            "and a Convolutional Neural Network trained "
            "on the MNIST dataset."
        ),
        font=("Arial", 12),
        fg=MUTED,
        bg=BG,
        wraplength=610,
        justify="left"
    ).pack(
        anchor="w"
    )


    # --------------------------------------------------------
    # HERO BUTTONS
    # --------------------------------------------------------

    hero_buttons = tk.Frame(
        hero_left,
        bg=BG
    )

    hero_buttons.pack(
        anchor="w",
        pady=28
    )


    # GET STARTED

    get_started_button = tk.Button(
        hero_buttons,
        text="GET STARTED  →",
        font=("Arial", 12, "bold"),
        bg=PRIMARY,
        fg=WHITE,
        activebackground=PRIMARY_HOVER,
        activeforeground=WHITE,
        width=17,
        height=2,
        bd=0,
        cursor="hand2",
        command=get_started
    )

    get_started_button.pack(
        side="left",
        padx=(0, 12)
    )

    add_hover(
        get_started_button,
        PRIMARY,
        PRIMARY_HOVER
    )


    # LEARN MORE

    learn_button = tk.Button(
        hero_buttons,
        text="LEARN MORE",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=TEXT,
        activebackground="#E2E8F0",
        activeforeground=TEXT,
        width=15,
        height=2,
        bd=1,
        cursor="hand2",
        command=show_about
    )

    learn_button.pack(
        side="left"
    )

    add_hover(
        learn_button,
        WHITE,
        "#E2E8F0"
    )


    # ========================================================
    # AI VISUAL CARD
    # ========================================================

    visual_card = tk.Frame(
        hero,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    visual_card.grid(
        row=0,
        column=1,
        sticky="nsew",
        padx=(15, 0)
    )


    tk.Label(
        visual_card,
        text="AI DIGIT ANALYSIS",
        font=("Arial", 11, "bold"),
        fg=MUTED,
        bg=WHITE
    ).pack(
        pady=(22, 8)
    )


    digit_canvas = tk.Canvas(
        visual_card,
        width=310,
        height=260,
        bg=DARK,
        highlightthickness=0
    )

    digit_canvas.pack(
        padx=25,
        pady=12
    )


    # GRID

    for x in range(30, 310, 30):

        digit_canvas.create_line(
            x,
            0,
            x,
            260,
            fill="#1E293B"
        )


    for y in range(30, 260, 30):

        digit_canvas.create_line(
            0,
            y,
            310,
            y,
            fill="#1E293B"
        )


    # DIGIT

    digit_canvas.create_text(
        155,
        120,
        text="7",
        font=("Arial", 150, "bold"),
        fill=WHITE
    )


    digit_canvas.create_text(
        155,
        230,
        text="PREDICTING...",
        font=("Arial", 11, "bold"),
        fill="#60A5FA"
    )


    tk.Label(
        visual_card,
        text="CNN CONFIDENCE   98.51%",
        font=("Arial", 12, "bold"),
        fg=PRIMARY,
        bg=WHITE
    ).pack(
        pady=(0, 23)
    )


    # ========================================================
    # INTRODUCTION
    # ========================================================

    intro = tk.Frame(
        content,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    intro.pack(
        fill="x",
        padx=65,
        pady=18
    )


    tk.Label(
        intro,
        text="What is Handwritten Digit Recognition?",
        font=("Arial", 24, "bold"),
        fg=TEXT,
        bg=WHITE
    ).pack(
        pady=(30, 14)
    )


    tk.Label(
        intro,
        text=(
            "Handwritten Digit Recognition is an Artificial Intelligence "
            "application that identifies numerical digits written by a person. "
            "DIGIT AI uses the MNIST dataset and a trained CNN model "
            "to recognize digits from 0 to 9."
        ),
        font=("Arial", 12),
        fg=TEXT_SECONDARY,
        bg=WHITE,
        wraplength=950,
        justify="center"
    ).pack(
        padx=60,
        pady=(0, 32)
    )


    # ========================================================
    # FEATURES
    # ========================================================

    feature_section = tk.Frame(
        content,
        bg=BG
    )

    feature_section.pack(
        fill="x",
        padx=65,
        pady=40
    )


    tk.Label(
        feature_section,
        text="Powerful Project Features",
        font=("Arial", 25, "bold"),
        fg=TEXT,
        bg=BG
    ).pack(
        pady=(0, 8)
    )


    tk.Label(
        feature_section,
        text="A complete AI-based handwritten digit recognition platform",
        font=("Arial", 12),
        fg=MUTED,
        bg=BG
    ).pack(
        pady=(0, 28)
    )


    cards = tk.Frame(
        feature_section,
        bg=BG
    )

    cards.pack(
        fill="x"
    )


    for i in range(3):

        cards.grid_columnconfigure(
            i,
            weight=1
        )


    def create_feature_card(
        column,
        number,
        title,
        description,
        color
    ):

        card = tk.Frame(
            cards,
            bg=color,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            padx=8,
            sticky="nsew"
        )


        tk.Label(
            card,
            text=number,
            font=("Arial", 26, "bold"),
            fg=PRIMARY,
            bg=color
        ).pack(
            pady=(25, 8)
        )


        tk.Label(
            card,
            text=title,
            font=("Arial", 14, "bold"),
            fg=TEXT,
            bg=color
        ).pack()


        tk.Label(
            card,
            text=description,
            font=("Arial", 10),
            fg=MUTED,
            bg=color,
            wraplength=270,
            justify="center"
        ).pack(
            padx=20,
            pady=(10, 25)
        )


    create_feature_card(
        0,
        "01",
        "Digit Recognition",
        "Recognize handwritten numerical digits using the trained CNN model.",
        BLUE_LIGHT
    )


    create_feature_card(
        1,
        "AI",
        "CNN Deep Learning",
        "Use Convolutional Neural Network techniques for image classification.",
        PURPLE_LIGHT
    )


    create_feature_card(
        2,
        "03",
        "Prediction History",
        "Store predictions, confidence scores and model information.",
        GREEN_LIGHT
    )


    # ========================================================
    # HOW IT WORKS
    # ========================================================

    process = tk.Frame(
        content,
        bg=WHITE
    )

    process.pack(
        fill="x",
        padx=65,
        pady=20
    )


    tk.Label(
        process,
        text="How DIGIT AI Works",
        font=("Arial", 25, "bold"),
        fg=TEXT,
        bg=WHITE
    ).pack(
        pady=(30, 8)
    )


    tk.Label(
        process,
        text="From handwritten input to intelligent prediction",
        font=("Arial", 12),
        fg=MUTED,
        bg=WHITE
    ).pack(
        pady=(0, 30)
    )


    steps_frame = tk.Frame(
        process,
        bg=WHITE
    )

    steps_frame.pack(
        fill="x",
        padx=20,
        pady=(0, 35)
    )


    steps = [
        ("01", "DRAW", "User draws a handwritten digit."),
        ("02", "PROCESS", "Image is prepared for analysis."),
        ("03", "CNN", "CNN extracts important features."),
        ("04", "PREDICT", "Model predicts the digit."),
        ("05", "RESULT", "Digit and confidence are displayed.")
    ]


    for i, (number, title, description) in enumerate(steps):

        steps_frame.grid_columnconfigure(
            i,
            weight=1
        )


        step = tk.Frame(
            steps_frame,
            bg=WHITE
        )

        step.grid(
            row=0,
            column=i,
            padx=6,
            sticky="n"
        )


        tk.Label(
            step,
            text=number,
            font=("Arial", 14, "bold"),
            fg=WHITE,
            bg=PRIMARY,
            width=5,
            height=2
        ).pack(
            pady=(0, 10)
        )


        tk.Label(
            step,
            text=title,
            font=("Arial", 11, "bold"),
            fg=TEXT,
            bg=WHITE
        ).pack()


        tk.Label(
            step,
            text=description,
            font=("Arial", 9),
            fg=MUTED,
            bg=WHITE,
            wraplength=145,
            justify="center"
        ).pack(
            pady=8
        )


    # ========================================================
    # MODEL PERFORMANCE
    # ========================================================

    performance = tk.Frame(
        content,
        bg=BG
    )

    performance.pack(
        fill="x",
        padx=65,
        pady=40
    )


    tk.Label(
        performance,
        text="Model Performance",
        font=("Arial", 25, "bold"),
        fg=TEXT,
        bg=BG
    ).pack(
        pady=(0, 8)
    )


    tk.Label(
        performance,
        text="Accuracy obtained from the current project implementation",
        font=("Arial", 12),
        fg=MUTED,
        bg=BG
    ).pack(
        pady=(0, 25)
    )


    models = [
        ("Logistic Regression", "90.50%"),
        ("K-Nearest Neighbors", "94.63%"),
        ("Support Vector Machine", "95.94%"),
        ("Convolutional Neural Network", "98.51%")
    ]


    for name, accuracy in models:

        row = tk.Frame(
            performance,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        row.pack(
            fill="x",
            padx=80,
            pady=4
        )


        tk.Label(
            row,
            text=name,
            font=("Arial", 11, "bold"),
            fg=TEXT_SECONDARY,
            bg=WHITE
        ).pack(
            side="left",
            padx=18,
            pady=12
        )


        tk.Label(
            row,
            text=accuracy,
            font=("Arial", 11, "bold"),
            fg=PRIMARY,
            bg=WHITE
        ).pack(
            side="right",
            padx=18
        )


    tk.Label(
        performance,
        text="★  Best Performing Model: CNN — 98.51%",
        font=("Arial", 14, "bold"),
        fg=PRIMARY_HOVER,
        bg=BG
    ).pack(
        pady=18
    )


    # ========================================================
    # TECHNOLOGY STACK
    # ========================================================

    technology = tk.Frame(
        content,
        bg=WHITE
    )

    technology.pack(
        fill="x",
        padx=65,
        pady=18
    )


    tk.Label(
        technology,
        text="Technology Stack",
        font=("Arial", 25, "bold"),
        fg=TEXT,
        bg=WHITE
    ).pack(
        pady=(30, 8)
    )


    tk.Label(
        technology,
        text="Technologies used to build DIGIT AI",
        font=("Arial", 12),
        fg=MUTED,
        bg=WHITE
    ).pack(
        pady=(0, 23)
    )


    tech_frame = tk.Frame(
        technology,
        bg=WHITE
    )

    tech_frame.pack(
        pady=(0, 30)
    )


    technologies = [
        "Python",
        "Tkinter",
        "NumPy",
        "Matplotlib",
        "Scikit-learn",
        "TensorFlow / Keras",
        "CNN",
        "MNIST",
        "MySQL"
    ]


    for tech in technologies:

        tk.Label(
            tech_frame,
            text=tech,
            font=("Arial", 10, "bold"),
            fg=TEXT,
            bg=BLUE_LIGHT,
            padx=16,
            pady=9
        ).pack(
            side="left",
            padx=4,
            pady=4
        )


    # ========================================================
    # CALL TO ACTION
    # ========================================================

    cta = tk.Frame(
        content,
        bg=NAV
    )

    cta.pack(
        fill="x",
        padx=65,
        pady=42
    )


    tk.Label(
        cta,
        text="Ready to Recognize Your Digit?",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=NAV
    ).pack(
        pady=(32, 8)
    )


    tk.Label(
        cta,
        text=(
            "Login to DIGIT AI and use the intelligent "
            "handwritten digit recognition system."
        ),
        font=("Arial", 11),
        fg="#CBD5E1",
        bg=NAV
    ).pack(
        pady=5
    )


    cta_button = tk.Button(
        cta,
        text="START RECOGNITION  →",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=NAV,
        activebackground="#E2E8F0",
        activeforeground=NAV,
        width=21,
        height=2,
        bd=0,
        cursor="hand2",
        command=get_started
    )

    cta_button.pack(
        pady=(20, 35)
    )

    add_hover(
        cta_button,
        WHITE,
        "#E2E8F0"
    )


    # ========================================================
    # FOOTER
    # ========================================================

    footer = tk.Frame(
        content,
        bg=DARK
    )

    footer.pack(
        fill="x"
    )


    tk.Label(
        footer,
        text="DIGIT AI",
        font=("Arial", 18, "bold"),
        fg=WHITE,
        bg=DARK
    ).pack(
        pady=(25, 5)
    )


    tk.Label(
        footer,
        text="Handwritten Digit Recognition using Machine Learning & Deep Learning",
        font=("Arial", 10),
        fg="#CBD5E1",
        bg=DARK
    ).pack()


    tk.Label(
        footer,
        text="MCA Major Project | 2026",
        font=("Arial", 9),
        fg="#94A3B8",
        bg=DARK
    ).pack(
        pady=(8, 25)
    )


    # ========================================================
    # MOUSE WHEEL
    # ========================================================

    def mouse_wheel(event):

        canvas.yview_scroll(
            int(-1 * (event.delta / 120)),
            "units"
        )


    root.bind_all(
        "<MouseWheel>",
        mouse_wheel
    )


    # ========================================================
    # START
    # ========================================================

    root.mainloop()


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    create_home_page()