# prfile = {
#     "name" : "Maxi",
#     "city": "Islampuer",
#     "course":"MCA"
# }
# print(prfile["course"])

# prfile["course"] = "Python backend"
# print(prfile["course"])
# prfile["skill"] = ["backend", "frontend","database"]

# print(prfile)

# print(prfile["skill"][1])

# prduct = [{"name":"Laptop","price":45000},
#           {"name" : "Mouse", "price":500}
#           ]
# print(prduct[1]["name"])

# prfile = {
#     "name" : "Maxi",
#     "city": "Islampuer",
#     "course":"MCA"
# }

# # DICTIONARY METHOD : 
# print(prfile.keys())
# print(prfile.values())
# print(prfile.items())
# print(prfile.get("name"))
# prfile.update({"cgpa":7.35})
# print(prfile.get("cgpa"))
# print(list(prfile))


# numbers1 = {2,3,4,5}
# numbers2 ={6,7,8,9,2,3};

# print(numbers1 - numbers2)

# numbers.update([6,7,8])
# print(numbers)
# numbers.remove(2)
# print(numbers)

# numbers = [1, 2, 2, 3, 4, 4]

# # print(numbers, len(numbers))

# # numbers.add(5)
# # numbers.remove(2)
# # numbers.discard(10)
# # print(numbers)
# print(type(numbers))
# print(numbers)
# print(set(numbers))

# your_skills = {"HTML", "CSS", "Python"}
# friend_skills = {"Python", "React", "HTML"}

# print(your_skills & friend_skills)
# print(your_skills | friend_skills)


student = {
    "name": "maxi",
    "age":19,
    "course":"mca",
    "city": "islampur",
    "class": 12
}
student["class"] = 10
student["phone"] = "9002519463"
print(student["phone"])
print(student["name"])
print(student["course"])
student.pop("phone")
print(student)
print(student.keys())
print(student.values())

if "name" in student:
    print("here the data of the student")

for key, value in student.items():
    print(key, ":" ,value)

# Task 3 — Remove and check
# 1. Remove the city key.
# 2. Check whether email exists.
# 3. Print all remaining keys.

product = {
    "name": "Laptop",
    "price": 45000,
    "brand": "HP",
    "stock": 10
}

for key, value in product.items():
    print(key,value)
    
