# ==========================================================
# INITIALIZE DATABASE
# File : database/initialize_database.py
# ==========================================================

import sqlite3
import os

# ----------------------------------------------------------
# DATABASE PATH
# ----------------------------------------------------------

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "sanitation.db"
)

# ----------------------------------------------------------
# CONNECT DATABASE
# ----------------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()

print("=" * 60)
print("CREATING SANITATION DSS DATABASE")
print("=" * 60)

# ==========================================================
# USERS TABLE
# ==========================================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS Users(

    User_ID INTEGER PRIMARY KEY AUTOINCREMENT,

    Full_Name TEXT NOT NULL,

    Email TEXT UNIQUE NOT NULL,

    Password TEXT NOT NULL,

    Role TEXT NOT NULL,

    Status TEXT DEFAULT 'Active',

    Created_Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

# ==========================================================
# RESEARCHER TABLE
# ==========================================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS Researcher(

    Researcher_ID INTEGER PRIMARY KEY AUTOINCREMENT,

    User_ID INTEGER,

    Department TEXT,

    Designation TEXT,

    Institute TEXT,

    FOREIGN KEY(User_ID)
    REFERENCES Users(User_ID)

)

""")

# ==========================================================
# PANCHAYAT TABLE
# ==========================================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS Panchayat(

    Panchayat_ID INTEGER PRIMARY KEY AUTOINCREMENT,

    User_ID INTEGER,

    Village_Name TEXT,

    District TEXT,

    State TEXT,

    Phone TEXT,

    FOREIGN KEY(User_ID)
    REFERENCES Users(User_ID)

)

""")

# ==========================================================
# LOGIN HISTORY TABLE
# ==========================================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS Login_History(

    Login_ID INTEGER PRIMARY KEY AUTOINCREMENT,

    User_ID INTEGER,

    Login_Time TIMESTAMP,

    Logout_Time TIMESTAMP,

    IPAddress TEXT,

    Status TEXT,

    FOREIGN KEY(User_ID)
    REFERENCES Users(User_ID)

)

""")

# ----------------------------------------------------------
# SAVE CHANGES
# ----------------------------------------------------------

connection.commit()

connection.close()

# ----------------------------------------------------------
# SUCCESS MESSAGE
# ----------------------------------------------------------

print()

print("Database Created Successfully")

print()

print("Tables Created Successfully")

print()

print("1. Users")

print("2. Researcher")

print("3. Panchayat")

print("4. Login_History")

print()

print("Database Location :")

print(DATABASE_PATH)

print()

print("=" * 60)
print("DATABASE INITIALIZATION COMPLETED")
print("=" * 60)