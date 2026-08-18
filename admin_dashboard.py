# ============================================================
# DIGIT AI - ADMIN DASHBOARD
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import subprocess
import sys
import os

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
            str(e)
        )

        return None


# ============================================================
# ADMIN DASHBOARD
# ============================================================

class AdminDashboard:

    def __init__(
        self,
        root,
        admin_id,
        admin_name,
        admin_email
    ):

        self.root = root

        self.admin_id = admin_id

        self.admin_name = admin_name

        self.admin_email = admin_email


        self.root.title(
            "DIGIT AI - Admin Dashboard"
        )


        # Increased window size
        self.root.geometry(
            "1350x800"
        )


        self.root.configure(
            bg="#f4f7fb"
        )


        self.create_ui()

        self.load_dashboard()


    # ========================================================
    # UI
    # ========================================================

    def create_ui(self):

        # ----------------------------------------------------
        # HEADER
        # ----------------------------------------------------

        header = tk.Frame(
            self.root,
            bg="#1f356f",
            height=100
        )

        header.pack(
            fill="x"
        )


        # ----------------------------------------------------
        # DIGIT AI LOGO / TITLE
        # ----------------------------------------------------

        tk.Label(
            header,
            text="DIGIT AI",
            font=("Arial", 32, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(
            x=35,
            y=25
        )


        # ----------------------------------------------------
        # ADMIN PANEL TITLE
        # ----------------------------------------------------

        tk.Label(
            header,
            text="ADMIN PANEL",
            font=("Arial", 17, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(
            x=250,
            y=38
        )


        # ----------------------------------------------------
        # ADMIN INFORMATION
        # ----------------------------------------------------

        admin_label = tk.Label(
            header,
            text=f"Admin: {self.admin_name}",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#1f356f",
            anchor="e"
        )

        admin_label.place(
            x=850,
            y=32,
            width=300,
            height=30
        )


        # ----------------------------------------------------
        # LOGOUT BUTTON
        # ----------------------------------------------------

        logout_button = tk.Button(
            header,
            text="LOGOUT",
            font=("Arial", 11, "bold"),
            bg="#e63950",
            fg="white",
            activebackground="#c92338",
            activeforeground="white",
            bd=0,
            relief="flat",
            cursor="hand2",
            command=self.logout
        )

        logout_button.place(
            x=1190,
            y=25,
            width=110,
            height=45
        )


        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        tk.Label(
            self.root,
            text="Administrator Dashboard",
            font=("Arial", 28, "bold"),
            fg="#173b78",
            bg="#f4f7fb"
        ).pack(
            pady=(30, 5)
        )


        tk.Label(
            self.root,
            text="Manage users, predictions and DIGIT AI system information",
            font=("Arial", 13),
            fg="#65758b",
            bg="#f4f7fb"
        ).pack(
            pady=(0, 25)
        )


        # ----------------------------------------------------
        # STATISTICS
        # ----------------------------------------------------

        stats_frame = tk.Frame(
            self.root,
            bg="#f4f7fb"
        )

        stats_frame.pack(
            fill="x",
            padx=35
        )


        self.users_card = self.create_stat_card(
            stats_frame,
            "TOTAL USERS",
            "0",
            "#2864e8"
        )

        self.users_card.grid(
            row=0,
            column=0,
            padx=10,
            sticky="nsew"
        )


        self.predictions_card = self.create_stat_card(
            stats_frame,
            "TOTAL PREDICTIONS",
            "0",
            "#16a34a"
        )

        self.predictions_card.grid(
            row=0,
            column=1,
            padx=10,
            sticky="nsew"
        )


        self.confidence_card = self.create_stat_card(
            stats_frame,
            "AVERAGE CONFIDENCE",
            "0.00%",
            "#7c3aed"
        )

        self.confidence_card.grid(
            row=0,
            column=2,
            padx=10,
            sticky="nsew"
        )


        self.model_card = self.create_stat_card(
            stats_frame,
            "AI MODEL",
            "CNN",
            "#f59e0b"
        )

        self.model_card.grid(
            row=0,
            column=3,
            padx=10,
            sticky="nsew"
        )


        for i in range(4):

            stats_frame.columnconfigure(
                i,
                weight=1
            )


        # ----------------------------------------------------
        # NAVIGATION BUTTONS
        # ----------------------------------------------------

        menu_frame = tk.Frame(
            self.root,
            bg="#f4f7fb"
        )

        menu_frame.pack(
            fill="x",
            padx=45,
            pady=30
        )


        tk.Button(
            menu_frame,
            text="MANAGE USERS",
            font=("Arial", 12, "bold"),
            bg="#2864e8",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.show_users
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=8,
            ipady=12
        )


        tk.Button(
            menu_frame,
            text="ALL PREDICTIONS",
            font=("Arial", 12, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.show_predictions
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=8,
            ipady=12
        )


        tk.Button(
            menu_frame,
            text="SYSTEM REPORT",
            font=("Arial", 12, "bold"),
            bg="#7c3aed",
            fg="white",
            activebackground="#6d28d9",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.show_report
        ).pack(
            side="left",
            expand=True,
            fill="x",
            padx=8,
            ipady=12
        )


        # ----------------------------------------------------
        # RECENT ACTIVITY
        # ----------------------------------------------------

        tk.Label(
            self.root,
            text="Recent Predictions",
            font=("Arial", 20, "bold"),
            fg="#173b78",
            bg="#f4f7fb"
        ).pack(
            pady=(0, 10)
        )


        table_frame = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=(0, 20)
        )


        columns = (
            "id",
            "user",
            "digit",
            "confidence",
            "model",
            "date"
        )


        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )


        self.table.heading(
            "id",
            text="ID"
        )

        self.table.heading(
            "user",
            text="User"
        )

        self.table.heading(
            "digit",
            text="Predicted Digit"
        )

        self.table.heading(
            "confidence",
            text="Confidence"
        )

        self.table.heading(
            "model",
            text="Model"
        )

        self.table.heading(
            "date",
            text="Date & Time"
        )


        self.table.column(
            "id",
            width=70,
            anchor="center"
        )

        self.table.column(
            "user",
            width=280
        )

        self.table.column(
            "digit",
            width=130,
            anchor="center"
        )

        self.table.column(
            "confidence",
            width=150,
            anchor="center"
        )

        self.table.column(
            "model",
            width=120,
            anchor="center"
        )

        self.table.column(
            "date",
            width=220,
            anchor="center"
        )


        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )


        self.table.configure(
            yscrollcommand=scrollbar.set
        )


        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )


        scrollbar.pack(
            side="right",
            fill="y"
        )


    # ========================================================
    # STAT CARD
    # ========================================================

    def create_stat_card(
        self,
        parent,
        title,
        value,
        color
    ):

        frame = tk.Frame(
            parent,
            bg="white",
            bd=1,
            relief="solid",
            height=115
        )


        tk.Frame(
            frame,
            bg=color,
            height=6
        ).pack(
            fill="x"
        )


        value_label = tk.Label(
            frame,
            text=value,
            font=("Arial", 24, "bold"),
            fg="#173b78",
            bg="white"
        )

        value_label.pack(
            pady=(15, 3)
        )


        tk.Label(
            frame,
            text=title,
            font=("Arial", 10, "bold"),
            fg="#51657d",
            bg="white"
        ).pack()


        frame.value_label = value_label

        return frame


    # ========================================================
    # LOAD DASHBOARD
    # ========================================================

    def load_dashboard(self):

        connection = get_connection()

        if connection is None:

            return


        cursor = None


        try:

            cursor = connection.cursor()


            # ------------------------------------------------
            # TOTAL USERS
            # ------------------------------------------------

            cursor.execute(
                "SELECT COUNT(*) FROM users"
            )

            total_users = cursor.fetchone()[0]


            # ------------------------------------------------
            # TOTAL PREDICTIONS
            # ------------------------------------------------

            cursor.execute(
                "SELECT COUNT(*) FROM predictions"
            )

            total_predictions = cursor.fetchone()[0]


            # ------------------------------------------------
            # AVERAGE CONFIDENCE
            # ------------------------------------------------

            cursor.execute(
                """
                SELECT AVG(confidence)
                FROM predictions
                """
            )

            result = cursor.fetchone()[0]

            average_confidence = (
                float(result)
                if result is not None
                else 0
            )


            # ------------------------------------------------
            # UPDATE CARDS
            # ------------------------------------------------

            self.users_card.value_label.config(
                text=str(total_users)
            )


            self.predictions_card.value_label.config(
                text=str(total_predictions)
            )


            self.confidence_card.value_label.config(
                text=f"{average_confidence:.2f}%"
            )


            self.model_card.value_label.config(
                text="CNN"
            )


            # ------------------------------------------------
            # RECENT PREDICTIONS
            # ------------------------------------------------

            self.load_recent_predictions(
                cursor
            )


        except mysql.connector.Error as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )


        finally:

            if cursor:

                cursor.close()

            if connection.is_connected():

                connection.close()


    # ========================================================
    # RECENT PREDICTIONS
    # ========================================================

    def load_recent_predictions(
        self,
        cursor
    ):

        for item in self.table.get_children():

            self.table.delete(item)


        query = """
    SELECT *
    FROM (
        SELECT
            p.id,
            u.full_name,
            p.predicted_digit,
            p.confidence,
            p.model_name,
            p.created_at
        FROM predictions p
        LEFT JOIN users u
            ON p.user_id = u.id
        ORDER BY p.id DESC
        LIMIT 10
    ) AS recent_predictions
    ORDER BY id ASC
"""

        try:

            cursor.execute(query)

            rows = cursor.fetchall()


            for row in rows:

                confidence = (
                    f"{float(row[3]):.2f}%"
                    if row[3] is not None
                    else "0.00%"
                )


                self.table.insert(
                    "",
                    tk.END,
                    values=(
                        row[0],
                        row[1] if row[1] else "Unknown",
                        row[2],
                        confidence,
                        row[4] if row[4] else "CNN",
                        row[5]
                    )
                )


        except mysql.connector.Error as e:

            print(
                "Prediction loading error:",
                e
            )


    # ========================================================
    # MANAGE USERS
    # ========================================================

    def show_users(self):
        """Open a polished user-management window."""

        window = tk.Toplevel(self.root)
        window.title("DIGIT AI - Manage Users")
        window.geometry("1180x720")
        window.minsize(1000, 620)
        window.configure(bg="#f4f7fb")

        # ========================================================
        # WINDOW HEADER
        # ========================================================
        header = tk.Frame(window, bg="#1f356f", height=105)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="DIGIT AI",
            font=("Arial", 28, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(x=28, y=18)

        tk.Label(
            header,
            text="|  USER MANAGEMENT",
            font=("Arial", 17, "bold"),
            fg="#dce6ff",
            bg="#1f356f"
        ).place(x=190, y=28)

        tk.Label(
            header,
            text="Manage registered users and account roles",
            font=("Arial", 10),
            fg="#c7d2fe",
            bg="#1f356f"
        ).place(x=192, y=59)

        close_btn = tk.Button(
            header,
            text="CLOSE",
            font=("Arial", 10, "bold"),
            bg="#e63950",
            fg="white",
            activebackground="#c92338",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=window.destroy
        )
        close_btn.place(relx=1.0, x=-28, y=30, anchor="ne", width=100, height=42)

        # ========================================================
        # SUMMARY AREA
        # ========================================================
        summary = tk.Frame(window, bg="#f4f7fb")
        summary.pack(fill="x", padx=30, pady=(22, 10))

        count_card = tk.Frame(
            summary,
            bg="white",
            bd=1,
            relief="solid",
            height=72
        )
        count_card.pack(side="left", fill="x", expand=True, padx=(0, 10))

        tk.Frame(count_card, bg="#2864e8", height=5).pack(fill="x")

        user_count_label = tk.Label(
            count_card,
            text="0",
            font=("Arial", 22, "bold"),
            fg="#173b78",
            bg="white"
        )
        user_count_label.pack(side="left", padx=(18, 8), pady=14)

        tk.Label(
            count_card,
            text="REGISTERED USERS",
            font=("Arial", 10, "bold"),
            fg="#64748b",
            bg="white"
        ).pack(side="left", pady=14)

        # ========================================================
        # SEARCH + REFRESH
        # ========================================================
        control = tk.Frame(summary, bg="#f4f7fb")
        control.pack(side="right")

        tk.Label(
            control,
            text="Search:",
            font=("Arial", 10, "bold"),
            fg="#334155",
            bg="#f4f7fb"
        ).pack(side="left", padx=(0, 7))

        search_var = tk.StringVar()
        search_entry = tk.Entry(
            control,
            textvariable=search_var,
            font=("Arial", 11),
            width=28,
            bd=1,
            relief="solid"
        )
        search_entry.pack(side="left", ipady=7)

        refresh_button = tk.Button(
            control,
            text="↻  REFRESH",
            font=("Arial", 10, "bold"),
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            bd=0,
            cursor="hand2"
        )
        refresh_button.pack(side="left", padx=(10, 0), ipady=7, ipadx=8)

        # ========================================================
        # TABLE CARD
        # ========================================================
        table_card = tk.Frame(
            window,
            bg="white",
            bd=1,
            relief="solid"
        )
        table_card.pack(fill="both", expand=True, padx=30, pady=(5, 20))

        table_title = tk.Frame(table_card, bg="white", height=55)
        table_title.pack(fill="x")
        table_title.pack_propagate(False)

        tk.Label(
            table_title,
            text="Registered Users",
            font=("Arial", 16, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(side="left", padx=18, pady=15)

        tk.Label(
            table_title,
            text="User ID  •  Name  •  Email  •  Role  •  Registration Date",
            font=("Arial", 9),
            fg="#64748b",
            bg="white"
        ).pack(side="right", padx=18, pady=17)

        table_area = tk.Frame(table_card, bg="white")
        table_area.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        columns = ("id", "name", "email", "role", "created")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "UserManagement.Treeview",
            background="white",
            foreground="#1e293b",
            fieldbackground="white",
            rowheight=42,
            font=("Arial", 10)
        )

        style.configure(
            "UserManagement.Treeview.Heading",
            background="#1f356f",
            foreground="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            padding=(8, 10)
        )

        style.map(
            "UserManagement.Treeview",
            background=[("selected", "#dbeafe")],
            foreground=[("selected", "#173b78")]
        )

        tree = ttk.Treeview(
            table_area,
            columns=columns,
            show="headings",
            style="UserManagement.Treeview"
        )

        headings = {
            "id": "ID",
            "name": "FULL NAME",
            "email": "EMAIL ADDRESS",
            "role": "ROLE",
            "created": "CREATED AT"
        }

        for col in columns:
            tree.heading(col, text=headings[col], anchor="center")

        tree.column("id", width=75, minwidth=60, anchor="center", stretch=False)
        tree.column("name", width=330, minwidth=220, anchor="center")
        tree.column("email", width=320, minwidth=230, anchor="center")
        tree.column("role", width=120, minwidth=90, anchor="center", stretch=False)
        tree.column("created", width=225, minwidth=180, anchor="center")

        y_scroll = ttk.Scrollbar(
            table_area,
            orient="vertical",
            command=tree.yview
        )
        x_scroll = ttk.Scrollbar(
            table_area,
            orient="horizontal",
            command=tree.xview
        )

        tree.configure(
            yscrollcommand=y_scroll.set,
            xscrollcommand=x_scroll.set
        )

        tree.pack(side="left", fill="both", expand=True)
        y_scroll.pack(side="right", fill="y")
        x_scroll.pack(side="bottom", fill="x")

        # Role-based row styling.
        tree.tag_configure("admin", background="#fff7ed", foreground="#9a3412")
        tree.tag_configure("user_even", background="#f8fafc", foreground="#1e293b")
        tree.tag_configure("user_odd", background="white", foreground="#1e293b")

        # ========================================================
        # DATA LOADING
        # ========================================================
        connection = get_connection()

        if connection is None:
            return

        cursor = None

        def load_users():
            nonlocal connection, cursor

            # Clear existing rows.
            for item in tree.get_children():
                tree.delete(item)

            connection = get_connection()
            if connection is None:
                return

            cursor = connection.cursor()

            try:
                cursor.execute(
                    """
                    SELECT
                        id,
                        full_name,
                        email,
                        role,
                        created_at
                    FROM users
                    ORDER BY id ASC
                    """
                )

                rows = cursor.fetchall()
                user_count_label.config(text=str(len(rows)))

                for index, row in enumerate(rows):
                    user_id, full_name, email, role, created_at = row

                    if created_at is not None:
                        try:
                            created_text = created_at.strftime("%Y-%m-%d %H:%M:%S")
                        except Exception:
                            created_text = str(created_at)
                    else:
                        created_text = "-"

                    role_text = str(role or "user").lower()

                    if role_text == "admin":
                        tag = "admin"
                        role_display = "ADMIN"
                    else:
                        tag = "user_even" if index % 2 == 0 else "user_odd"
                        role_display = "USER"

                    tree.insert(
                        "",
                        tk.END,
                        values=(
                            user_id,
                            full_name or "-",
                            email or "-",
                            role_display,
                            created_text
                        ),
                        tags=(tag,)
                    )

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    f"Unable to load users.\n\n{e}",
                    parent=window
                )

            finally:
                if cursor is not None:
                    cursor.close()
                    cursor = None
                if connection is not None and connection.is_connected():
                    connection.close()
                    connection = None

        def filter_users(*args):
            search_text = search_var.get().strip().lower()

            for item in tree.get_children():
                tree.delete(item)

            connection_local = get_connection()
            if connection_local is None:
                return

            cursor_local = connection_local.cursor()

            try:
                cursor_local.execute(
                    """
                    SELECT
                        id,
                        full_name,
                        email,
                        role,
                        created_at
                    FROM users
                    ORDER BY id ASC
                    """
                )

                rows = cursor_local.fetchall()
                visible_count = 0

                for row in rows:
                    user_id, full_name, email, role, created_at = row

                    searchable = " ".join([
                        str(user_id or ""),
                        str(full_name or ""),
                        str(email or ""),
                        str(role or "")
                    ]).lower()

                    if search_text and search_text not in searchable:
                        continue

                    created_text = (
                        created_at.strftime("%Y-%m-%d %H:%M:%S")
                        if hasattr(created_at, "strftime")
                        else str(created_at or "-")
                    )

                    role_text = str(role or "user").lower()
                    if role_text == "admin":
                        tag = "admin"
                        role_display = "ADMIN"
                    else:
                        tag = "user_even" if visible_count % 2 == 0 else "user_odd"
                        role_display = "USER"

                    tree.insert(
                        "",
                        tk.END,
                        values=(
                            user_id,
                            full_name or "-",
                            email or "-",
                            role_display,
                            created_text
                        ),
                        tags=(tag,)
                    )

                    visible_count += 1

                user_count_label.config(text=str(visible_count))

            except mysql.connector.Error as e:
                messagebox.showerror(
                    "Database Error",
                    f"Unable to search users.\n\n{e}",
                    parent=window
                )

            finally:
                cursor_local.close()
                connection_local.close()

        search_var.trace_add("write", filter_users)
        refresh_button.config(command=load_users)

        # Initial load.
        load_users()

        # Footer.
        tk.Label(
            window,
            text="DIGIT AI  •  User Management  •  Database: digit_ai",
            font=("Arial", 9),
            fg="#64748b",
            bg="#f4f7fb"
        ).pack(pady=(0, 10))

        search_entry.focus_set()


    # ========================================================
    # ALL PREDICTIONS
    # ========================================================

    def show_predictions(self):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "DIGIT AI - All Predictions"
        )

        window.geometry(
            "1100x650"
        )

        window.configure(
            bg="#f4f7fb"
        )


        tk.Label(
            window,
            text="All Prediction Records",
            font=("Arial", 25, "bold"),
            fg="#173b78",
            bg="#f4f7fb"
        ).pack(
            pady=20
        )


        frame = tk.Frame(
            window,
            bg="white"
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )


        columns = (
            "id",
            "user",
            "digit",
            "confidence",
            "model",
            "date"
        )


        tree = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )


        headings = {
            "id": "ID",
            "user": "User",
            "digit": "Predicted Digit",
            "confidence": "Confidence",
            "model": "Model",
            "date": "Date & Time"
        }


        for col in columns:

            tree.heading(
                col,
                text=headings[col]
            )


        tree.column(
            "id",
            width=70,
            anchor="center"
        )

        tree.column(
            "user",
            width=250
        )

        tree.column(
            "digit",
            width=130,
            anchor="center"
        )

        tree.column(
            "confidence",
            width=140,
            anchor="center"
        )

        tree.column(
            "model",
            width=100,
            anchor="center"
        )

        tree.column(
            "date",
            width=200,
            anchor="center"
        )


        tree.pack(
            fill="both",
            expand=True
        )


        connection = get_connection()


        if connection:

            cursor = connection.cursor()


            try:

                cursor.execute(
                    """
                    SELECT
                        p.id,
                        u.full_name,
                        p.predicted_digit,
                        p.confidence,
                        p.model_name,
                        p.created_at
                    FROM predictions p
                    LEFT JOIN users u
                        ON p.user_id = u.id
                   ORDER BY p.id ASC
                    """
                )


                for row in cursor.fetchall():

                    confidence = (
                        f"{float(row[3]):.2f}%"
                        if row[3] is not None
                        else "0.00%"
                    )


                    tree.insert(
                        "",
                        tk.END,
                        values=(
                            row[0],
                            row[1] if row[1] else "Unknown",
                            row[2],
                            confidence,
                            row[4] if row[4] else "CNN",
                            row[5]
                        )
                    )


            except mysql.connector.Error as e:

                messagebox.showerror(
                    "Database Error",
                    str(e),
                    parent=window
                )


            finally:

                cursor.close()

                connection.close()


    # ========================================================
    # SYSTEM REPORT
    # ========================================================

    def show_report(self):
        """Open a professional, live system report window."""

        window = tk.Toplevel(self.root)
        window.title("DIGIT AI - System Report")
        window.geometry("1200x760")
        window.minsize(1050, 680)
        window.configure(bg="#f4f7fb")

        # ====================================================
        # HEADER
        # ====================================================
        header = tk.Frame(window, bg="#1f356f", height=105)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="DIGIT AI",
            font=("Arial", 28, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(x=30, y=17)

        tk.Label(
            header,
            text="|  SYSTEM REPORT",
            font=("Arial", 17, "bold"),
            fg="#dce6ff",
            bg="#1f356f"
        ).place(x=190, y=28)

        tk.Label(
            header,
            text="Live overview of users, predictions, AI model and database",
            font=("Arial", 10),
            fg="#c7d2fe",
            bg="#1f356f"
        ).place(x=192, y=59)

        tk.Label(
            header,
            text=f"Administrator: {self.admin_name}",
            font=("Arial", 10, "bold"),
            fg="white",
            bg="#1f356f"
        ).place(relx=1.0, x=-145, y=28, anchor="ne")

        close_btn = tk.Button(
            header,
            text="CLOSE",
            font=("Arial", 10, "bold"),
            bg="#e63950",
            fg="white",
            activebackground="#c92338",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=window.destroy
        )
        close_btn.place(relx=1.0, x=-28, y=55, anchor="ne", width=100, height=38)

        # ====================================================
        # SCROLLABLE CONTENT
        # ====================================================
        outer = tk.Frame(window, bg="#f4f7fb")
        outer.pack(fill="both", expand=True)

        canvas = tk.Canvas(
            outer,
            bg="#f4f7fb",
            highlightthickness=0
        )
        scrollbar = ttk.Scrollbar(
            outer,
            orient="vertical",
            command=canvas.yview
        )
        content = tk.Frame(canvas, bg="#f4f7fb")

        content.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        def resize_content(event):
            canvas.itemconfig(canvas_window, width=event.width)

        canvas.bind("<Configure>", resize_content)
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ====================================================
        # DATABASE VALUES
        # ====================================================
        connection = get_connection()
        if connection is None:
            window.destroy()
            return

        cursor = connection.cursor()

        try:
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = int(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT COUNT(*) FROM predictions")
            total_predictions = int(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT AVG(confidence) FROM predictions")
            avg_result = cursor.fetchone()[0]
            average_confidence = float(avg_result or 0)

            cursor.execute("SELECT COUNT(*) FROM predictions WHERE DATE(created_at) = CURDATE()")
            today_predictions = int(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
            admin_count = int(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT COUNT(*) FROM users WHERE role <> 'admin' OR role IS NULL")
            regular_users = int(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT predicted_digit, COUNT(*) AS total FROM predictions GROUP BY predicted_digit ORDER BY total DESC, predicted_digit ASC LIMIT 1")
            popular_result = cursor.fetchone()
            most_predicted_digit = str(popular_result[0]) if popular_result else "-"
            most_predicted_count = int(popular_result[1]) if popular_result else 0

            cursor.execute("SELECT MAX(confidence) FROM predictions")
            max_confidence = float(cursor.fetchone()[0] or 0)

            cursor.execute("SELECT MIN(created_at), MAX(created_at) FROM predictions")
            date_range = cursor.fetchone()
            first_prediction = date_range[0] if date_range else None
            latest_prediction = date_range[1] if date_range else None

            cursor.execute("SELECT model_name, COUNT(*) FROM predictions GROUP BY model_name ORDER BY COUNT(*) DESC LIMIT 1")
            model_result = cursor.fetchone()
            model_name = str(model_result[0]) if model_result and model_result[0] else "CNN"

        except mysql.connector.Error as e:
            messagebox.showerror(
                "Database Error",
                f"Unable to generate system report.\n\n{e}",
                parent=window
            )
            cursor.close()
            connection.close()
            window.destroy()
            return
        finally:
            try:
                cursor.close()
            except Exception:
                pass
            try:
                connection.close()
            except Exception:
                pass

        # ====================================================
        # REPORT TITLE
        # ====================================================
        tk.Label(
            content,
            text="System Overview",
            font=("Arial", 25, "bold"),
            fg="#173b78",
            bg="#f4f7fb"
        ).pack(pady=(24, 3))

        tk.Label(
            content,
            text="DIGIT AI • AI-Based Handwritten Digit Recognition System",
            font=("Arial", 11),
            fg="#64748b",
            bg="#f4f7fb"
        ).pack(pady=(0, 20))

        # ====================================================
        # STAT CARDS
        # ====================================================
        stats = tk.Frame(content, bg="#f4f7fb")
        stats.pack(fill="x", padx=30)

        def report_card(parent, value, title, color, column):
            card = tk.Frame(parent, bg="white", bd=1, relief="solid", height=115)
            card.grid(row=0, column=column, padx=7, sticky="nsew")
            card.grid_propagate(False)

            tk.Frame(card, bg=color, height=6).pack(fill="x")
            tk.Label(
                card,
                text=value,
                font=("Arial", 23, "bold"),
                fg="#173b78",
                bg="white"
            ).pack(pady=(16, 2))
            tk.Label(
                card,
                text=title,
                font=("Arial", 9, "bold"),
                fg="#64748b",
                bg="white"
            ).pack()

        for i in range(4):
            stats.columnconfigure(i, weight=1)

        report_card(stats, str(total_users), "REGISTERED USERS", "#2864e8", 0)
        report_card(stats, str(total_predictions), "TOTAL PREDICTIONS", "#16a34a", 1)
        report_card(stats, f"{average_confidence:.2f}%", "AVERAGE CONFIDENCE", "#7c3aed", 2)
        report_card(stats, str(today_predictions), "TODAY'S PREDICTIONS", "#f59e0b", 3)

        # ====================================================
        # TWO INFORMATION PANELS
        # ====================================================
        panels = tk.Frame(content, bg="#f4f7fb")
        panels.pack(fill="x", padx=30, pady=22)
        panels.columnconfigure(0, weight=1)
        panels.columnconfigure(1, weight=1)

        def info_panel(parent, title, color, items, column):
            panel = tk.Frame(parent, bg="white", bd=1, relief="solid")
            panel.grid(row=0, column=column, padx=7, sticky="nsew")

            tk.Frame(panel, bg=color, height=6).pack(fill="x")
            tk.Label(
                panel,
                text=title,
                font=("Arial", 15, "bold"),
                fg="#173b78",
                bg="white"
            ).pack(anchor="w", padx=18, pady=(14, 8))

            for label, value in items:
                row = tk.Frame(panel, bg="white")
                row.pack(fill="x", padx=18, pady=5)

                tk.Label(
                    row,
                    text=label,
                    font=("Arial", 10, "bold"),
                    fg="#64748b",
                    bg="white",
                    anchor="w"
                ).pack(side="left")

                tk.Label(
                    row,
                    text=value,
                    font=("Arial", 10, "bold"),
                    fg="#1e293b",
                    bg="white",
                    anchor="e"
                ).pack(side="right")

            tk.Frame(panel, bg="white", height=12).pack()

        info_panel(
            panels,
            "Artificial Intelligence",
            "#7c3aed",
            [
                ("Model", model_name),
                ("Application", "Handwritten Digit Recognition"),
                ("Supported Digits", "0 - 9"),
                ("Highest Confidence", f"{max_confidence:.2f}%"),
                ("Most Predicted Digit", f"{most_predicted_digit} ({most_predicted_count} times)")
            ],
            0
        )

        info_panel(
            panels,
            "Database & Users",
            "#2864e8",
            [
                ("Database", "digit_ai"),
                ("Users Table", "users"),
                ("Predictions Table", "predictions"),
                ("Administrators", str(admin_count)),
                ("Regular Users", str(regular_users))
            ],
            1
        )

        # ====================================================
        # ACTIVITY PERIOD
        # ====================================================
        activity = tk.Frame(content, bg="white", bd=1, relief="solid")
        activity.pack(fill="x", padx=37, pady=(0, 20))

        tk.Frame(activity, bg="#16a34a", height=6).pack(fill="x")

        tk.Label(
            activity,
            text="Prediction Activity",
            font=("Arial", 15, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(anchor="w", padx=18, pady=(14, 8))

        def format_dt(value):
            if value is None:
                return "No prediction records"
            try:
                return value.strftime("%d %b %Y  •  %H:%M:%S")
            except Exception:
                return str(value)

        activity_rows = [
            ("First Recorded Prediction", format_dt(first_prediction)),
            ("Latest Recorded Prediction", format_dt(latest_prediction)),
            ("Predictions Recorded Today", str(today_predictions)),
            ("Most Frequently Predicted Digit", f"Digit {most_predicted_digit}  •  {most_predicted_count} predictions")
        ]

        for label, value in activity_rows:
            row = tk.Frame(activity, bg="white")
            row.pack(fill="x", padx=18, pady=5)

            tk.Label(
                row,
                text=label,
                font=("Arial", 10, "bold"),
                fg="#64748b",
                bg="white",
                anchor="w"
            ).pack(side="left")

            tk.Label(
                row,
                text=value,
                font=("Arial", 10, "bold"),
                fg="#1e293b",
                bg="white",
                anchor="e"
            ).pack(side="right")

        tk.Frame(activity, bg="white", height=12).pack()

        # ====================================================
        # SYSTEM STATUS
        # ====================================================
        status = tk.Frame(content, bg="white", bd=1, relief="solid")
        status.pack(fill="x", padx=37, pady=(0, 20))

        tk.Frame(status, bg="#f59e0b", height=6).pack(fill="x")

        tk.Label(
            status,
            text="System Status",
            font=("Arial", 15, "bold"),
            fg="#173b78",
            bg="white"
        ).pack(anchor="w", padx=18, pady=(14, 10))

        status_items = [
            ("DATABASE", "CONNECTED", "#16a34a"),
            ("AI MODEL", f"{model_name} AVAILABLE", "#16a34a"),
            ("APPLICATION", "RUNNING", "#16a34a")
        ]

        status_row = tk.Frame(status, bg="white")
        status_row.pack(fill="x", padx=18, pady=(0, 16))

        for label, value, color in status_items:
            box = tk.Frame(status_row, bg="#f8fafc", bd=1, relief="solid")
            box.pack(side="left", fill="x", expand=True, padx=5, ipady=8)

            tk.Label(
                box,
                text="●  " + label,
                font=("Arial", 9, "bold"),
                fg="#64748b",
                bg="#f8fafc"
            ).pack()

            tk.Label(
                box,
                text=value,
                font=("Arial", 10, "bold"),
                fg=color,
                bg="#f8fafc"
            ).pack(pady=(3, 0))

        # ====================================================
        # ADMIN INFORMATION
        # ====================================================
        admin_panel = tk.Frame(content, bg="#eef4ff", bd=1, relief="solid")
        admin_panel.pack(fill="x", padx=37, pady=(0, 20))

        tk.Label(
            admin_panel,
            text="Report Administrator",
            font=("Arial", 12, "bold"),
            fg="#173b78",
            bg="#eef4ff"
        ).pack(side="left", padx=18, pady=12)

        tk.Label(
            admin_panel,
            text=f"{self.admin_name}  •  {self.admin_email}",
            font=("Arial", 10),
            fg="#475569",
            bg="#eef4ff"
        ).pack(side="right", padx=18, pady=12)

        # ====================================================
        # FOOTER
        # ====================================================
        tk.Label(
            content,
            text="DIGIT AI  •  AI-Based Handwritten Digit Recognition System  •  Database: digit_ai",
            font=("Arial", 9),
            fg="#64748b",
            bg="#f4f7fb"
        ).pack(pady=(0, 18))

    # ========================================================
    # LOGOUT
    # ========================================================

    def logout(self):
        answer = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if answer:
            try:
                self.root.destroy()

                import subprocess
                import sys
                import os

                login_path = os.path.join(
                    os.path.dirname(os.path.abspath(__file__)),
                    "login.py"
                )

                subprocess.Popen(
                    [sys.executable, login_path],
                    cwd=os.path.dirname(login_path)
                )

            except Exception as e:
                messagebox.showerror(
                    "Logout Error",
                    f"Unable to return to Login page.\n\n{e}"
                )


# ============================================================
# OPEN ADMIN DASHBOARD
# ============================================================

def open_admin_dashboard(
    admin_id,
    admin_name,
    admin_email
):

    root = tk.Tk()


    AdminDashboard(
        root,
        admin_id,
        admin_name,
        admin_email
    )


    root.mainloop()


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    # Test using the admin account from your database

    open_admin_dashboard(
        3,
        "Harshada Chandrakant Shejawal",
        "harshu@gmail.com"
    )