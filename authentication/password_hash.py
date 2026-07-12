# ==========================================================
# PASSWORD HASHING MODULE
# File : authentication/password_hash.py
# ==========================================================

import bcrypt


# ==========================================================
# HASH PASSWORD
# ==========================================================

def hash_password(password):
    """
    Convert Plain Password into Encrypted Password
    """

    password = password.encode("utf-8")

    salt = bcrypt.gensalt(rounds=12)

    hashed_password = bcrypt.hashpw(password, salt)

    return hashed_password.decode("utf-8")


# ==========================================================
# VERIFY PASSWORD
# ==========================================================

def verify_password(plain_password, hashed_password):
    """
    Verify User Password
    """

    try:

        plain_password = plain_password.encode("utf-8")

        hashed_password = hashed_password.encode("utf-8")

        return bcrypt.checkpw(
            plain_password,
            hashed_password
        )

    except Exception:

        return False


# ==========================================================
# PASSWORD STRENGTH CHECK
# ==========================================================

def password_strength(password):
    """
    Check whether password is strong enough.
    """

    if len(password) < 8:
        return False

    has_upper = any(c.isupper() for c in password)

    has_lower = any(c.islower() for c in password)

    has_digit = any(c.isdigit() for c in password)

    has_symbol = any(not c.isalnum() for c in password)

    return has_upper and has_lower and has_digit and has_symbol


# ==========================================================
# TEST MODULE
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("PASSWORD HASHING TEST")
    print("=" * 60)

    password = input("Enter Password : ")

    print()

    if password_strength(password):

        print("Password Strength : Strong")

    else:

        print("Password Strength : Weak")

    encrypted = hash_password(password)

    print()

    print("Encrypted Password")

    print("--------------------------------")

    print(encrypted)

    print()

    print("Verification Result")

    print("--------------------------------")

    if verify_password(password, encrypted):

        print("Password Matched")

    else:

        print("Password Incorrect")

    print()

    print("=" * 60)