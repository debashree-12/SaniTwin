# ==========================================================
# PHASE 3.2.1
# USER REGISTRATION MODULE
# File : authentication/register.py
# ==========================================================

import sqlite3
import os

from authentication.password_hash import hash_password

# ----------------------------------------------------------
# DATABASE PATH
# ----------------------------------------------------------

DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "database",
    "sanitation.db"
)

DATABASE_PATH = os.path.abspath(DATABASE_PATH)


# ==========================================================
# REGISTER USER FUNCTION
# ==========================================================

def register_user(

    full_name,
    email,
    password,
    role,

    department=None,
    designation=None,
    institute=None,

    village_name=None,
    district=None,
    state=None,
    phone=None

):

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    # ------------------------------------------------------
    # CHECK EMAIL ALREADY EXISTS
    # ------------------------------------------------------

    cursor.execute(

        "SELECT * FROM Users WHERE Email=?",

        (email,)

    )

    user = cursor.fetchone()

    if user:

        connection.close()

        return False, "Email already exists."

    # ------------------------------------------------------
    # HASH PASSWORD
    # ------------------------------------------------------

    encrypted_password = hash_password(password)

    # ------------------------------------------------------
    # INSERT INTO USERS TABLE
    # ------------------------------------------------------

    cursor.execute(

        """

        INSERT INTO Users

        (

        Full_Name,

        Email,

        Password,

        Role

        )

        VALUES

        (?,?,?,?)

        """,

        (

        full_name,

        email,

        encrypted_password,

        role

        )

    )

    # ------------------------------------------------------
    # GET USER ID
    # ------------------------------------------------------

    user_id = cursor.lastrowid

    # ------------------------------------------------------
    # INSERT RESEARCHER DETAILS
    # ------------------------------------------------------

    if role.lower() == "researcher":

        cursor.execute(

            """

            INSERT INTO Researcher

            (

            User_ID,

            Department,

            Designation,

            Institute

            )

            VALUES

            (?,?,?,?)

            """,

            (

            user_id,

            department,

            designation,

            institute

            )

        )

    # ------------------------------------------------------
    # INSERT PANCHAYAT DETAILS
    # ------------------------------------------------------

    elif role.lower() == "panchayat":

        cursor.execute(

            """

            INSERT INTO Panchayat

            (

            User_ID,

            Village_Name,

            District,

            State,

            Phone

            )

            VALUES

            (?,?,?,?,?)

            """,

            (

            user_id,

            village_name,

            district,

            state,

            phone

            )

        )

    # ------------------------------------------------------
    # SAVE DATABASE
    # ------------------------------------------------------

    connection.commit()

    connection.close()

    return True, "Registration Successful"


# ==========================================================
# TEST MODULE
# ==========================================================

if __name__ == "__main__":

    print("="*60)
    print("SANITATION DSS REGISTRATION TEST")
    print("="*60)

    print()

    role = input("Role (Researcher/Panchayat): ")

    print()

    name = input("Full Name : ")

    email = input("Email : ")

    password = input("Password : ")

    print()

    if role.lower() == "researcher":

        department = input("Department : ")

        designation = input("Designation : ")

        institute = input("Institute : ")

        status, message = register_user(

            name,

            email,

            password,

            role,

            department,

            designation,

            institute

        )

    elif role.lower() == "panchayat":

        village = input("Village Name : ")

        district = input("District : ")

        state = input("State : ")

        phone = input("Phone : ")

        status, message = register_user(

            name,

            email,

            password,

            role,

            village_name=village,

            district=district,

            state=state,

            phone=phone

        )

    else:

        print()

        print("Invalid Role")

        exit()

    print()

    print(message)

    print()

    print("="*60)