def login(username, password):
    if username == "admin" and password == "admin123":
        return "Login successful"
    else:
        return "Invalid username or password"


if __name__ == "__main__":
    print(login("admin", "admin123"))