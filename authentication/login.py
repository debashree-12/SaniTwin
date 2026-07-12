import sqlite3
import os

from authentication.password_hash import verify_password

DATABASE_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "database", "sanitation.db")
)


def login_user(email, password):

    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM Users
        WHERE Email = ?
    """, (email,))

    user = cursor.fetchone()

    if user is None:
        conn.close()
        return False, "Email not found", None

    if verify_password(password, user["Password"]):

        cursor.execute("""
            INSERT INTO Login_History(User_ID, Login_Time, Status)
            VALUES (?, datetime('now'), 'Success')
        """, (user["User_ID"],))

        conn.commit()
        conn.close()

        return True, "Login Successful", dict(user)

    else:

        cursor.execute("""
            INSERT INTO Login_History(User_ID, Login_Time, Status)
            VALUES (?, datetime('now'), 'Failed')
        """, (user["User_ID"],))

        conn.commit()
        conn.close()

        return False, "Incorrect Password", None