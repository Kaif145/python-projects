# a = 5
# b= 10
# sum = a+b #its soter the sum of tow numbers
# print(sum)

# input form user

# a = float(input("Enterd A value :"))
# b =int(input("Enterd B Vlaus :"))

# print("Here is the Sum :",(a+b)/2)

# square = int(input("Enter the Side Size"))

# print(square*square)

# number = 100000
# if number == 0:
#     print("zero")
# elif number >0:
#     print("positive")
# else :
#     print("nagative")

# Write a Python program that:
# 1. Takes a number from the user.
# 2. Checks whether it's positive, negative, or zero.
# 3. Checks whether it's even or odd.

# num =int(input("enter the Number here : "))

# if num == 0 :
#     print("Zero")
# elif num > 0 :
#     print("Positive")
# else:
#     print("negitive")

# if num%2 == 0:
#     print("odd")
# else:
#     print("Even")

# authorized_users = {"kaif", "rahul", "amit", "john"}

# userName = str(input("enter yoour userName : "))
# is_athorized  = False
# for user in authorized_users :
#     if(user == userName):
#         print("Access Greanted")   
#         is_athorized = True   
# if(is_athorized == False):
#     print("Access Denied")

# if userName in authorized_users :
#     print("access Greanted")
# else:
#     print("access denied")

resturents = [
    {
        "id": 1,
        "restaurant": "timeOut cafe",
        "owner": "Akber Hussine",
        "location":"Islampur",
        "quantity":20
    },
    {
         "id": 2,
        "restaurant": "hot cafe",
        "owner": "iqbal Hussine",
        "location":"Islampur",
        "quantity":40
    },
]

for name in resturents:
    print(name["restaurant"])