import sqlite3

# Hardcoded secret
API_KEY = "sk_live_123456789abcdef"

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # SQL Injection vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print("Executing:", query)

    cursor.execute(query)

    user = cursor.fetchone()

    conn.close()

    return user


def save_password(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Password stored in plaintext
    cursor.execute(
        "INSERT INTO users(username,password) VALUES (?,?)",
        (username, password)
    )

    conn.commit()
    conn.close()


def divide(a, b):
    try:
        return a / b
    except Exception as e:
        # Information disclosure
        print(e)
        return None


if __name__ == "__main__":

    username = input("Username: ")
    password = input("Password: ")

    print(login(username, password))