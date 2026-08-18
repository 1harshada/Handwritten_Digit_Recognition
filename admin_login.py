# ============================================================
# DIGIT AI - ADMIN LOGIN
# ============================================================

import tkinter as tk
from tkinter import messagebox
import mysql.connector


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "DigitAI@123"
DB_NAME = "digit_ai"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():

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


# ============================================================
# ADMIN LOGIN WINDOW
# ============================================================

class AdminLogin:

    def __init__(self, root):

        self.root = root

        self.root.title("DIGIT AI - Admin Login")

        self.root.geometry("900x650")

        self.root.configure(bg="#f4f7fb")

        self.root.resizable(False, False)

        self.create_ui()


    # ========================================================
    # CREATE UI
    # ========================================================

    def create_ui(self):

        # ----------------------------------------------------
        # HEADER
        # ----------------------------------------------------

        header = tk.Frame(
            self.root,
            bg="#1f356f",
            height=130
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="DIGIT AI",
            font=("Arial", 38, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(
            x=55,
            y=35
        )

        tk.Label(
            header,
            text="ADMIN PANEL",
            font=("Arial", 20, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(
            x=280,
            y=48
        )


        # ----------------------------------------------------
        # MAIN CARD
        # ----------------------------------------------------

        card = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )

        card.place(
            x=230,
            y=180,
            width=440,
            height=390
        )


        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        tk.Label(
            card,
            text="Administrator Login",
            font=("Arial", 25, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(pady=(35, 5))


        tk.Label(
            card,
            text="Login to manage DIGIT AI",
            font=("Arial", 12),
            fg="#6b7c93",
            bg="white"
        ).pack(pady=(0, 25))


        # ----------------------------------------------------
        # EMAIL
        # ----------------------------------------------------

        tk.Label(
            card,
            text="Email Address",
            font=("Arial", 12, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(
            anchor="w",
            padx=45
        )

        self.email_entry = tk.Entry(
            card,
            font=("Arial", 13),
            bd=1,
            relief="solid"
        )

        self.email_entry.pack(
            fill="x",
            padx=45,
            ipady=8,
            pady=(5, 15)
        )


        # ----------------------------------------------------
        # PASSWORD
        # ----------------------------------------------------

        tk.Label(
            card,
            text="Password",
            font=("Arial", 12, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(
            anchor="w",
            padx=45
        )

        self.password_entry = tk.Entry(
            card,
            font=("Arial", 13),
            bd=1,
            relief="solid",
            show="*"
        )

        self.password_entry.pack(
            fill="x",
            padx=45,
            ipady=8,
            pady=(5, 20)
        )


        # ----------------------------------------------------
        # LOGIN BUTTON
        # ----------------------------------------------------

        tk.Button(
            card,
            text="ADMIN LOGIN",
            font=("Arial", 13, "bold"),
            fg="white",
            bg="#2864e8",
            activebackground="#174dbd",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.admin_login
        ).pack(
            fill="x",
            padx=45,
            ipady=10
        )


        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        tk.Label(
            self.root,
            text="DIGIT AI - Handwritten Digit Recognition System",
            font=("Arial", 10),
            fg="#7890ad",
            bg="#f4f7fb"
        ).pack(
            side="bottom",
            pady=20
        )


        # Enter key
        self.root.bind(
            "<Return>",
            lambda event: self.admin_login()
        )


        self.email_entry.focus()


    # ========================================================
    # ADMIN LOGIN
    # ========================================================

    def admin_login(self):

        email = self.email_entry.get().strip()

        password = self.password_entry.get().strip()


        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if email == "":

            messagebox.showwarning(
                "Required",
                "Please enter your email address."
            )

            self.email_entry.focus()

            return


        if password == "":

            messagebox.showwarning(
                "Required",
                "Please enter your password."
            )

            self.password_entry.focus()

            return


        # ----------------------------------------------------
        # DATABASE
        # ----------------------------------------------------

        connection = get_connection()

        if connection is None:

            return


        cursor = None


        try:

            cursor = connection.cursor(dictionary=True)


            query = """
                SELECT id, full_name, email, role
                FROM users
                WHERE email = %s
                AND password = %s
                AND role = 'admin'
                LIMIT 1
            """


            cursor.execute(
                query,
                (email, password)
            )


            admin = cursor.fetchone()


            # ------------------------------------------------
            # ADMIN FOUND
            # ------------------------------------------------

            if admin:

                messagebox.showinfo(
                    "Login Successful",
                    f"Welcome Administrator,\n\n{admin['full_name']}"
                )


                self.root.destroy()


                # Open admin dashboard
                import admin_dashboard

                admin_dashboard.open_admin_dashboard(
                    admin["id"],
                    admin["full_name"],
                    admin["email"]
                )


            # ------------------------------------------------
            # NOT ADMIN
            # ------------------------------------------------

            else:

                messagebox.showerror(
                    "Access Denied",
                    "Invalid administrator credentials.\n\n"
                    "Only users with Admin role can access "
                    "the Admin Panel."
                )


                self.password_entry.delete(
                    0,
                    tk.END
                )

                self.password_entry.focus()


        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                f"Login failed.\n\n{e}"
            )


        finally:

            if cursor:

                cursor.close()

            if connection.is_connected():

                connection.close()


# ============================================================
# OPEN ADMIN LOGIN
# ============================================================

def open_admin_login():

    root = tk.Tk()

    AdminLogin(root)

    root.mainloop()


# ============================================================
# RUN DIRECTLY
# ============================================================

if __name__ == "__main__":

    open_admin_login()