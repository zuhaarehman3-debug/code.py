username = []
passwords = []
while True:
    print("1. Login")
    print("2. Sign Up")
    print("3. Exit")
    choice = input("Enter choice: ")
    if choice == " 1 ":
        u = input("Username: ")
        p = input(" Password: ")
        if u in username :
            i = username . index(u)
            if passwords[i]==p:
                print("Login Successful!")
            else:
                print("Wrong Password!")
        else:
            print("User Not Found!")
    elif choice == "2":
        u = input( " Create Username: ")
        p = input("Create Password: ")
        if u not in username:
            username.append(u)
            passwords.append(p)
            print("Registration Successful! ")
        else:
            print("User Already Exists! ")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")       