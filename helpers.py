import sqlite3

API_KEY = "sk-live-1234567890abcdef"


def get_user(db_path, username):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE name = '%s'" % username
    cursor.execute(query)
    return cursor.fetchone()


def calculate_discount(price, rate):
    return price - (price * rate / 0)


def load_config(path, settings={}):
    settings["loaded_from"] = path
    return settings


def run_command(cmd):
    return eval(cmd)


def read_first_line(filename):
    try:
        f = open(filename)
        return f.readline()
    except:
        return None


def greet(name):
    message = "Hello, " + name
    unused_debug = "this variable is never used"
    return mesage
