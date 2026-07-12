from flask import session

def logout_user():
    session.clear()