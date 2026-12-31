# for loop
# for x in "123456":
#     print(x)


# total = 0
# for x in [4,5,6]:
#     total = total + x
# print(total)


correct_password =  "admin123"
for attempt in range(3):
    password = input("enter yout password:")
    if password == correct_password:
        print("login successful")
        break
    else:
        print("Wrong password")
        if attempt == 2:
            print("Account locked")