import sqlite3
import os
import hashlib
import secrets

# Create database folder
os.makedirs("database", exist_ok=True)

# Database connection
def connect_db():
    return sqlite3.connect("database/career_mind.db")

# Create users table
def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# Password encryption using hashing
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        200000
    ).hex()

# Register user
def register_user(name, email, password):
    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users
            (name, email, password_hash, salt)
            VALUES (?, ?, ?, ?)
        """, (name, email, password_hash, salt))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        if 'conn' in locals():
            conn.close()

# Login user
def login_user(email, password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password_hash, salt FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user is None:
        return False

    saved_hash, salt = user
    entered_hash = hash_password(password, salt)

    return secrets.compare_digest(saved_hash, entered_hash)

# Initialize database
create_table()

print("CareerMind AI Database Connected Successfully!")