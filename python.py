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
        "resturent": "timeOut cafe",
        "owner": "Akber Hussine",
        "location":"Islampur",
        "quantity":20
    },
    {
         "id": 2,
        "resturent": "hot cafe",
        "owner": "iqbal Hussine",
        "location":"Islampur",
        "quantity":40
    },
]

resturents.append({
     "id": 3,
            "resturent": "burger cafe",
            "owner": " Hussine",
            "location":"siliguri",
            "quantity":40
})

total_oil = 0
biggest_supplire = 0
biggest_supplire_name = ""
for res_info in resturents:
    print(res_info)
    total_oil+=res_info["quantity"]
    if(biggest_supplire < res_info["quantity"]):
        biggest_supplire = res_info["quantity"]
        biggest_supplire_name = res_info["resturent"]

print (total_oil)
print(biggest_supplire_name," Total oil : ",biggest_supplire)

resturents.append({
    "id" : 4,
    "resturent": "al cafe",
    "owner": "not mention ",
    "location":"purniya",
    "quantity":50
})
print(resturents[3])
# del resturents[0]
# resturents.remove({ "id": 2,
#         "restaurant": "hot cafe",
#         "owner": "iqbal Hussine",
#         "location":"Islampur",
#         "quantity":40})
# for name in resturents:
#     if(name["id"] == 1):
#         del name
#     else:
#         print(name["restaurant"])

# for res in resturents:
#     if(res["id"] == 2):
#         res["restaurant"] = "maxi cafe"
#     print(res["restaurant"])

# sorted_resturents = sorted(resturents,key=lambda x: x["restaurant"])
# total_number_res = 0
# for res in sorted_resturents:
#     print(res["restaurant"])
#     total_number_res+=1
# print(total_number_res)




    
    
    
