attempts = 0
def login(password):
    global attempts
    if attempts >= 3:
        print("Account locked")      #if we dont write this line, user can login even  after locked
    elif password == "Python123":
        print("Login successful")
    else:
        attempts += 1
        left = 3-attempts
        if left == 0:
            print("Acount Locked")
        else:
            print("Wrong password. Attempts left:",left)
login("Python123")
login("Pyth123")
login("Pyth123")
login("Pyth123")
login("Python123")
login("Python123")















