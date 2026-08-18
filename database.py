# ============================================================
# DIGIT AI - DATABASE MODULE
# ============================================================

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

        connection = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )

        return connection

    except mysql.connector.Error as e:

        print("Database Connection Error:")
        print(e)

        return None


# ============================================================
# USER-SPECIFIC TOTAL PREDICTIONS
# ============================================================

def get_total_predictions(user_id):

    connection = get_connection()

    if connection is None:
        return 0

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT COUNT(*)
        FROM predictions
        WHERE user_id = %s
        """

        cursor.execute(query, (user_id,))

        result = cursor.fetchone()

        if result:
            return int(result[0])

        return 0

    except mysql.connector.Error as e:

        print("Error getting total predictions:")
        print(e)

        return 0

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# USER-SPECIFIC AVERAGE CONFIDENCE
# ============================================================

def get_average_confidence(user_id):

    connection = get_connection()

    if connection is None:
        return 0.0

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT AVG(confidence)
        FROM predictions
        WHERE user_id = %s
        """

        cursor.execute(query, (user_id,))

        result = cursor.fetchone()

        if result and result[0] is not None:
            return float(result[0])

        return 0.0

    except mysql.connector.Error as e:

        print("Error getting average confidence:")
        print(e)

        return 0.0

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# USER-SPECIFIC MODEL NAME
# ============================================================

def get_model_name(user_id):

    connection = get_connection()

    if connection is None:
        return "CNN"

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT model_name
        FROM predictions
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT 1
        """

        cursor.execute(query, (user_id,))

        result = cursor.fetchone()

        if result and result[0]:
            return str(result[0])

        return "CNN"

    except mysql.connector.Error as e:

        print("Error getting model name:")
        print(e)

        return "CNN"

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# USER INFORMATION
# ============================================================

def get_user(user_id):

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:

        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT id, full_name, email
        FROM users
        WHERE id = %s
        """

        cursor.execute(query, (user_id,))

        return cursor.fetchone()

    except mysql.connector.Error as e:

        print("Error getting user:")
        print(e)

        return None

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# USER-SPECIFIC DASHBOARD STATISTICS
# ============================================================

def get_dashboard_statistics(user_id):

    return {
        "total_predictions": get_total_predictions(user_id),
        "average_confidence": get_average_confidence(user_id),
        "model_name": get_model_name(user_id)
    }


# ============================================================
# TOTAL USERS
# ============================================================

def get_total_users():

    connection = get_connection()

    if connection is None:
        return 0

    cursor = None

    try:

        cursor = connection.cursor()

        query = """
        SELECT COUNT(*)
        FROM users
        """

        cursor.execute(query)

        result = cursor.fetchone()

        if result:
            return int(result[0])

        return 0

    except mysql.connector.Error as e:

        print("Error getting total users:")
        print(e)

        return 0

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# ============================================================
# TEST DATABASE MODULE
# ============================================================

if __name__ == "__main__":

    print("=" * 55)
    print("DIGIT AI - DATABASE TEST")
    print("=" * 55)

    connection = get_connection()

    if connection:

        print("Database Connection : SUCCESS")

        connection.close()

        print("Total Users         :", get_total_users())

        print("=" * 55)

    else:

        print("Database Connection : FAILED")

        print("=" * 55)