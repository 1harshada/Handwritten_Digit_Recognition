import tkinter as tk
from tkinter import messagebox
import mysql.connector
import subprocess
import sys
import os

# ============================================================
# DIGIT AI - LOGIN
# FINAL USER / ADMIN ROLE ROUTING
# ============================================================

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "DigitAI@123"
DB_NAME = "digit_ai"

PROJECT_FOLDER = os.path.dirname(os.path.abspath(__file__))


def get_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )


def start_page(filename, *arguments):
    """
    Starts another DIGIT AI page from the SAME project folder.
    cwd is deliberately set so imports such as database.py,
    recognition.py and history.py work correctly.
    """
    path = os.path.join(PROJECT_FOLDER, filename)

    if not os.path.isfile(path):
        raise FileNotFoundError(
            f"{filename} was not found in:\n{PROJECT_FOLDER}"
        )

    command = [sys.executable, path]
    command.extend(str(arg) for arg in arguments)

    subprocess.Popen(
        command,
        cwd=PROJECT_FOLDER
    )


def open_user_dashboard(user_id):
    try:
        start_page("dashboard.py", user_id)
        root.destroy()
    except Exception as e:
        messagebox.showerror(
            "User Dashboard Error",
            "Login was successful, but the User Dashboard "
            "could not be opened.\n\n"
            f"{e}"
        )


def open_admin_dashboard(admin_id, admin_name, admin_email):
    try:
        start_page(
            "admin_dashboard.py",
            admin_id,
            admin_name,
            admin_email
        )
        root.destroy()
    except Exception as e:
        messagebox.showerror(
            "Admin Dashboard Error",
            "Admin login was successful, but the Admin Dashboard "
            "could not be opened.\n\n"
            f"{e}"
        )


def open_signup():
    try:
        start_page("signup.py")
        root.destroy()
    except Exception as e:
        messagebox.showerror(
            "Sign Up Error",
            f"Unable to open Sign Up page.\n\n{e}"
        )


def login_user():
    email = email_entry.get().strip()
    password = password_entry.get()

    if not email:
        messagebox.showwarning(
            "Missing Information",
            "Please enter your email."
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

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                id,
                full_name,
                email,
                role
            FROM users
            WHERE email = %s
              AND password = %s
            LIMIT 1
            """,
            (email, password)
        )

        user = cursor.fetchone()

        if not user:
            messagebox.showerror(
                "Login Failed",
                "Invalid Email or Password."
            )
            password_entry.delete(0, tk.END)
            password_entry.focus()
            return

        user_id = user["id"]
        user_name = user["full_name"]
        user_email = user["email"]

        # IMPORTANT: role comes ONLY from the database.
        role = str(user.get("role") or "user").strip().lower()

        if role == "admin":
            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {user_name}!\n\nRole: ADMIN"
            )

            open_admin_dashboard(
                user_id,
                user_name,
                user_email
            )

        else:
            messagebox.showinfo(
                "Login Successful",
                f"Welcome, {user_name}!\n\nRole: USER"
            )

            open_user_dashboard(user_id)

    except mysql.connector.Error as e:
        messagebox.showerror(
            "Database Error",
            f"Unable to connect to database.\n\n{e}"
        )

    except Exception as e:
        messagebox.showerror(
            "Login Error",
            f"Something went wrong.\n\n{e}"
        )

    finally:
        try:
            if cursor:
                cursor.close()
        except Exception:
            pass

        try:
            if connection and connection.is_connected():
                connection.close()
        except Exception:
            pass


def toggle_password():
    password_entry.config(
        show="" if show_password_var.get() else "*"
    )


# ============================================================
# LOGIN WINDOW
# ============================================================

root = tk.Tk()
root.title("DIGIT AI - Login")
root.geometry("1200x700")
root.minsize(1000, 650)
root.configure(bg="#F4F7FB")

NAVY = "#1D3268"
BLUE = "#2F66E5"
WHITE = "#FFFFFF"
TEXT = "#173568"
GRAY = "#71839B"
LIGHT_BG = "#F4F7FB"
BORDER = "#D5DDEB"

header = tk.Frame(
    root,
    bg=NAVY,
    height=135
)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="DIGIT AI",
    font=("Arial", 34, "bold"),
    fg=WHITE,
    bg=NAVY
).pack(side="left", padx=60)

main_frame = tk.Frame(
    root,
    bg=LIGHT_BG
)
main_frame.pack(fill="both", expand=True)

card = tk.Frame(
    main_frame,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)
card.place(
    relx=0.5,
    rely=0.48,
    anchor="center",
    width=520,
    height=430
)

tk.Label(
    card,
    text="Welcome Back",
    font=("Arial", 28, "bold"),
    fg=NAVY,
    bg=WHITE
).pack(pady=(25, 2))

tk.Label(
    card,
    text="Login to DIGIT AI",
    font=("Arial", 14),
    fg=GRAY,
    bg=WHITE
).pack(pady=(0, 22))

form = tk.Frame(card, bg=WHITE)
form.pack(fill="x", padx=55)

tk.Label(
    form,
    text="Email",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
).pack(fill="x", pady=(0, 4))

email_entry = tk.Entry(
    form,
    font=("Arial", 13),
    bd=1,
    relief="solid"
)
email_entry.pack(
    fill="x",
    ipady=6,
    pady=(0, 14)
)

tk.Label(
    form,
    text="Password",
    font=("Arial", 13, "bold"),
    fg=TEXT,
    bg=WHITE,
    anchor="w"
).pack(fill="x", pady=(0, 4))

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
    pady=(0, 7)
)

show_password_var = tk.BooleanVar(value=False)

tk.Checkbutton(
    form,
    text="Show Password",
    variable=show_password_var,
    command=toggle_password,
    font=("Arial", 10),
    fg=GRAY,
    bg=WHITE,
    activebackground=WHITE
).pack(anchor="w", pady=(0, 10))

tk.Button(
    form,
    text="LOGIN",
    command=login_user,
    font=("Arial", 13, "bold"),
    fg=WHITE,
    bg=BLUE,
    activebackground="#2458C7",
    activeforeground=WHITE,
    bd=0,
    cursor="hand2"
).pack(
    fill="x",
    ipady=7,
    pady=(0, 9)
)

tk.Button(
    form,
    text="Don't have an account?  Sign Up",
    command=open_signup,
    font=("Arial", 10, "bold"),
    fg=BLUE,
    bg=WHITE,
    activebackground=WHITE,
    activeforeground=BLUE,
    bd=0,
    cursor="hand2"
).pack()

tk.Label(
    root,
    text="Handwritten Digit Recognition using Machine Learning & Deep Learning",
    font=("Arial", 10),
    fg=GRAY,
    bg=LIGHT_BG
).pack(side="bottom", pady=(0, 8))

root.bind("<Return>", lambda event: login_user())
email_entry.focus()
root.mainloop()