import tkinter as tk
from tkinter import messagebox
import re
import mysql.connector


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="DigitAI@123",
        database="digit_ai"
    )


# ============================================================
# OPEN LOGIN PAGE
# ============================================================

def open_login():
    try:
        import login

        # If login.py contains main(), use it
        if hasattr(login, "main"):
            login.main()
        else:
            messagebox.showerror(
                "Login Error",
                "login.py does not contain a main() function."
            )

    except Exception as e:
        messagebox.showerror(
            "Login Error",
            f"Unable to open Login page.\n\n{e}"
        )


# ============================================================
# SHOW / HIDE PASSWORD
# ============================================================

def toggle_password():

    if show_password_var.get():

        password_entry.config(show="")
        confirm_password_entry.config(show="")

    else:

        password_entry.config(show="*")
        confirm_password_entry.config(show="*")


# ============================================================
# BACK TO LOGIN
# ============================================================

def back_to_login():

    answer = messagebox.askyesno(
        "Back to Login",
        "Do you want to go back to the Login page?"
    )

    if answer:

        root.destroy()
        open_login()


# ============================================================
# CREATE ACCOUNT
# ============================================================

def create_account():

    full_name = full_name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()
    confirm_password = confirm_password_entry.get()

    # --------------------------------------------------------
    # EMPTY FIELD CHECK
    # --------------------------------------------------------

    if not full_name:

        messagebox.showwarning(
            "Missing Information",
            "Please enter your full name."
        )

        full_name_entry.focus()
        return

    if not email:

        messagebox.showwarning(
            "Missing Information",
            "Please enter your email address."
        )

        email_entry.focus()
        return

    if not password:

        messagebox.showwarning(
            "Missing Information",
            "Please enter your password."
        )

        password_entry.focus()
        return

    if not confirm_password:

        messagebox.showwarning(
            "Missing Information",
            "Please confirm your password."
        )

        confirm_password_entry.focus()
        return

    # --------------------------------------------------------
    # NAME VALIDATION
    # --------------------------------------------------------

    if len(full_name) < 2:

        messagebox.showwarning(
            "Invalid Name",
            "Please enter a valid full name."
        )

        full_name_entry.focus()
        return

    # --------------------------------------------------------
    # EMAIL VALIDATION
    # --------------------------------------------------------

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):

        messagebox.showwarning(
            "Invalid Email",
            "Please enter a valid email address."
        )

        email_entry.focus()
        return

    # --------------------------------------------------------
    # PASSWORD VALIDATION
    # --------------------------------------------------------

    if len(password) < 6:

        messagebox.showwarning(
            "Weak Password",
            "Password must contain at least 6 characters."
        )

        password_entry.focus()
        return

    # --------------------------------------------------------
    # PASSWORD MATCH
    # --------------------------------------------------------

    if password != confirm_password:

        messagebox.showerror(
            "Password Error",
            "Password and Confirm Password do not match."
        )

        confirm_password_entry.focus()
        return

    connection = None
    cursor = None

    try:

        # ----------------------------------------------------
        # DATABASE CONNECTION
        # ----------------------------------------------------

        connection = get_connection()
        cursor = connection.cursor()

        # ----------------------------------------------------
        # CHECK WHETHER EMAIL ALREADY EXISTS
        # ----------------------------------------------------

        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:

            messagebox.showerror(
                "Account Already Exists",
                "An account with this email already exists.\n\n"
                "Please login using this email."
            )

            email_entry.focus()
            return

        # ----------------------------------------------------
        # INSERT USER
        #
        # IMPORTANT:
        # Your table contains full_name, not name.
        # ----------------------------------------------------

        query = """
            INSERT INTO users
            (full_name, email, password)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (full_name, email, password)
        )

        connection.commit()

        # ----------------------------------------------------
        # SUCCESS MESSAGE
        # ----------------------------------------------------

        messagebox.showinfo(
            "Account Created",
            f"Welcome to DIGIT AI, {full_name}!\n\n"
            "Your account has been created successfully.\n\n"
            "Please login with your new account."
        )

        # ----------------------------------------------------
        # CLOSE SIGNUP
        # ----------------------------------------------------

        root.destroy()

        # ----------------------------------------------------
        # OPEN LOGIN AUTOMATICALLY
        # ----------------------------------------------------

        open_login()

    except mysql.connector.Error as err:

        if connection:
            connection.rollback()

        messagebox.showerror(
            "Database Error",
            f"Unable to create account.\n\n{err}"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Something went wrong.\n\n{e}"
        )

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("DIGIT AI - Sign Up")

# Smaller, fixed professional window
root.geometry("1200x800")

root.minsize(1000, 700)

root.configure(
    bg="#F4F7FB"
)


# ============================================================
# COLORS
# ============================================================

NAVY = "#1D3268"
BLUE = "#2F66E5"
WHITE = "#FFFFFF"
TEXT = "#173568"
GRAY = "#6B7C93"
LIGHT_BG = "#F4F7FB"
BORDER = "#D5DDEB"


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    root,
    bg=NAVY,
    height=135
)

header.pack(
    fill="x"
)

header.pack_propagate(False)


logo = tk.Label(
    header,
    text="DIGIT AI",
    font=("Arial", 34, "bold"),
    fg=WHITE,
    bg=NAVY
)

logo.pack(
    side="left",
    padx=60
)


# ============================================================
# MAIN AREA
# ============================================================

main_frame = tk.Frame(
    root,
    bg=LIGHT_BG
)

main_frame.pack(
    fill="both",
    expand=True
)


# ============================================================
# SIGNUP CARD
# ============================================================

card = tk.Frame(
    main_frame,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)

card.place(
    relx=0.5,
    rely=0.49,
    anchor="center",
    width=600,
    height=570
)


# ============================================================
# TITLE
# ============================================================

title_label = tk.Label(
    card,
    text="Create Account",
    font=("Arial", 28, "bold"),
    fg=NAVY,
    bg=WHITE
)

title_label.pack(
    pady=(22, 2)
)


# ============================================================
# SUBTITLE
# ============================================================

subtitle_label = tk.Label(
    card,
    text="Create your DIGIT AI account",
    font=("Arial", 14),
    fg=GRAY,
    bg=WHITE
)

subtitle_label.pack(
    pady=(0, 18)
)


# ============================================================
# FORM
# ============================================================

form = tk.Frame(
    card,
    bg=WHITE
)

form.pack(
    padx=55,
    fill="x"
)


# ============================================================
# FULL NAME
# ============================================================

full_name_label = tk.Label(
    form,
    text="Full Name",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
)

full_name_label.pack(
    fill="x",
    pady=(0, 4)
)


full_name_entry = tk.Entry(
    form,
    font=("Arial", 13),
    bd=1,
    relief="solid"
)

full_name_entry.pack(
    fill="x",
    ipady=6,
    pady=(0, 12)
)


# ============================================================
# EMAIL
# ============================================================

email_label = tk.Label(
    form,
    text="Email Address",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
)

email_label.pack(
    fill="x",
    pady=(0, 4)
)


email_entry = tk.Entry(
    form,
    font=("Arial", 13),
    bd=1,
    relief="solid"
)

email_entry.pack(
    fill="x",
    ipady=6,
    pady=(0, 12)
)


# ============================================================
# PASSWORD
# ============================================================

password_label = tk.Label(
    form,
    text="Password",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
)

password_label.pack(
    fill="x",
    pady=(0, 4)
)


password_entry = tk.Entry(
    form,
    font=("Arial", 13),
    bd=1,
    relief="solid",
    show="*"
)

password_entry.pack(
    fill="x",
    ipady=6,
    pady=(0, 12)
)


# ============================================================
# CONFIRM PASSWORD
# ============================================================

confirm_password_label = tk.Label(
    form,
    text="Confirm Password",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
)

confirm_password_label.pack(
    fill="x",
    pady=(0, 4)
)


confirm_password_entry = tk.Entry(
    form,
    font=("Arial", 13),
    bd=1,
    relief="solid",
    show="*"
)

confirm_password_entry.pack(
    fill="x",
    ipady=6,
    pady=(0, 7)
)


# ============================================================
# SHOW PASSWORD
# ============================================================

show_password_var = tk.BooleanVar(
    value=False
)

show_password_check = tk.Checkbutton(
    form,
    text="Show Password",
    variable=show_password_var,
    command=toggle_password,
    font=("Arial", 11),
    fg=GRAY,
    bg=WHITE,
    activebackground=WHITE,
    activeforeground=GRAY
)

show_password_check.pack(
    anchor="w",
    pady=(0, 10)
)


# ============================================================
# CREATE ACCOUNT BUTTON
# ============================================================

create_button = tk.Button(
    form,
    text="CREATE ACCOUNT",
    command=create_account,
    font=("Arial", 13, "bold"),
    fg=WHITE,
    bg=BLUE,
    activebackground="#2458C7",
    activeforeground=WHITE,
    bd=0,
    cursor="hand2"
)

create_button.pack(
    fill="x",
    ipady=7,
    pady=(0, 7)
)


# ============================================================
# LOGIN LINK
# ============================================================

login_button = tk.Button(
    form,
    text="Already have an account?  Login",
    command=back_to_login,
    font=("Arial", 11, "bold"),
    fg=BLUE,
    bg=WHITE,
    activebackground=WHITE,
    activeforeground="#2458C7",
    bd=0,
    cursor="hand2"
)

login_button.pack(
    pady=(0, 2)
)


# ============================================================
# FOOTER
# ============================================================

footer = tk.Label(
    root,
    text="Handwritten Digit Recognition using Machine Learning & Deep Learning",
    font=("Arial", 10),
    fg="#71839B",
    bg=LIGHT_BG
)

footer.pack(
    side="bottom",
    pady=(0, 10)
)


# ============================================================
# KEYBOARD ENTER
# ============================================================

root.bind(
    "<Return>",
    lambda event: create_account()
)


# ============================================================
# FOCUS FIRST FIELD
# ============================================================

full_name_entry.focus()


# ============================================================
# START
# ============================================================

root.mainloop()