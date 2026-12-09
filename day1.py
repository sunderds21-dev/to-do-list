# # # # # name=("vijay")
# # # # # age=29
# # # # # height=6.1
# # # # # print("my name is",name,"age is",age,"height",height)

# # # # # name=input("enter name:")
# # # # # print("hi",name)
# # # # # age=int(input("Enter your age:"))
# # # # # print("Your age is:",age)
# # # # # height=float(input("enter height:"))
# # # # # print("your height is:",height)

# # # # # name="roopus"
# # # # # age=20
# # # # # height=6.1
# # # # # alive=True
# # # # # print(name)
# # # # # print(age)
# # # # # print(height)
# # # # # print(alive)

# # # # # print(type(name))
# # # # # print(type(age))
# # # # # print(type(height))
# # # # # print(type(alive))

# # # # # print(type(5))

# # # # # name="roopus"
# # # # # age=str(20)
# # # # # print(name+" is "+age+"years old")

# # # # # age=int(input("enter age"))
# # # # # if (age>=18):

# # # # #     print("eligible")
# # # # # else:
# # # # #     print("not eligible")


# # # # # marks=int(input("enter mark"))
# # # # # if (marks>90):
# # # # #     print("grade A")
# # # # # elif marks>75: 
# # # # #     print("gb") 
# # # # # elif marks>50:
# # # # #     print("gc")
# # # # # else:
# # # # #     print("f") 


# # # # #  marks = float(input("Enter mark: "))

# # # # # if marks > 90:
# # # # #     print("Grade A")
# # # # # elif marks > 75:
# # # # #     print("Grade B")
# # # # # elif marks > 50:
# # # # #     print("Grade C")
# # # # # else:
# # # # #     print("Fail")


# # # # username=input("Enter username")
# # # # password=input("Enter password")

# # # # if username == "admin"and password =="1234":
# # # #     print("login successfull")
# # # # elif username == "admin":
# # # #     print("wrong password")

# # # # else:
# # # #     print("user does not exists")

# # # for i in range(0,11,2):
# # #     print(i)

# # number = int(input("Enter a number:"))

# # for i in range(1,11):
# #     print(number,"x",i,"=",number*i)

# students=["Jayashree","Mothish","Pavan","Utkarsh"]
# for name in students:
#     print("Hi",name)

# # data = {"username":"Xyz",
# #         "password":123
# # }
# # username=input("Enter username")
# # password=input("Enter password")

# # if username in data:
# #     if data[username]==password:
# #         print("successfull")
# #     else:
# #         print("wrong password")
# # else:
# #     print("does not exists")


# # data = {
# #     "username": "Xyz",
# #     "password": "123"
# # }

# # username = input("Enter username: ")
# # password = input("Enter password: ")

# # if username == data["username"]:
# #     if password == data["password"]:
# #         print("Successful login")
# #     else:
# #         print("Wrong password")
# # else:
# #     print("Username does not exist")



# data = {
#     "username": "Xyz",
#     "password": "123"
# }

# username = input("Enter username: ")
# password = input("Enter password: ")

# if username == data["username"]:
#     print("Username authorized")
# else:
#     print("Invalid username")

# if password == data["password"]:
#     print("Password authorized")
# else:
#     print("Invalid password")



# data=[{"username":"rahul","password":"sunde"},{"username":"roj","password":"sora"}]
# dict1=data[0]
# print(dict1["username"])
# data.append({"username":"mona","password":"raaj"})
# print(data[-1])


# data={}
# while True:
#     print("option1:signup")
#     print("option2:signin")
#     print("option3:exit")
#     option=int(input(":"))
#     if option ==1:
#         username =input("enter username: ")
#         password =input("enter password: ")
#         data.append({"username":roopus,"password":Salva})
#         print("signed up")
#     elif option ==2:
#         username =input("enter username: ")
#         password =input("enter password: ")
#         for user in data:
#             if user["username"]==username and user["password"]==password:
#                 print("logged in")
#                 found=True
#             elif user["username"]==username and user["password"]==password:
#                 print("wrong password")
#         if not found:
#             print("wrong username")            





# data = []

# while True:
#     print("\nOption 1: Signup")
#     print("Option 2: Signin")
#     print("Option 3: Exit")

#     option = int(input("Enter option: "))

#     if option == 1:
#         username = input("Enter username: ")
#         password = input("Enter password: ")

#         data.append({"username": username, "password": password})
#         print("Signed up successfully")

#     elif option == 2:
#         username = input("Enter username: ")
#         password = input("Enter password: ")

#         found = False

#         for user in data:
#             if user["username"] == username:
#                 if user["password"] == password:
#                     print("Logged in successfully")
#                     found = True
#                 else:
#                     print("Wrong password")
#                     found = True
#                 break

#         if not found:
#             print("Wrong username")

#     elif option == 3:
#         print("Exiting...")
#         break

#     else:
#         print("Invalid option")



# def sum(num1,num2):
#     output= num1+num2
#     return output
# print(sum(4,5))


# def mul(num1,num2):
#     output= num1*num2
#     return output
# print(mul(4,5))


# def div(num1,num2):
#     output= num1/num2
#     return output
# print(div(4,5))


# def sub(num1,num2):
#     output= num1-num2
#     return output
# print(sub(4,5))


# file=open("data.txt","w")
# file.write("punda\n")
# file.write("hello chinnu punda")
# file.close()



# file=open("data.txt","r")
# data=file.read()
# print(data)


