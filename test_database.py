from database import register_user, login_user

# Register user
result = register_user(
    "Harshit",
    "harshit@gmail.com",
    "123456"
)

print("Registration:", result)

# Login user
login = login_user(
    "harshit@gmail.com",
    "123456"
)

print("Login:", login)