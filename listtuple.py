# WAP TO ASK USER TO ENTER NAMES OF THEIR 3 FAVORITE MOVIES & STORE THEM IN A LIST

# favmoviesLitst = []
# movie1 = str(input("enter movie 1"))
# favmoviesLitst.append(movie1)

# movie2 = input("enter movie 2")
# favmoviesLitst.append(movie2)

# movie3 = input("enter movie 3")
# favmoviesLitst.append(movie3)

# print(favmoviesLitst)


# ls = [1,2,1,2,1]

# list2 = ls.copy()

# ls.reverse()

# print(ls==list2)l

# if(ls == list2):
#     print("Is plandrome")
# else:
#     print("Not a plandrom")

# WAP to count the number of students with "A" grade on the following tupe

# grads = ("C","D","A","A","B","B","A")

# ls = list(grads)
# print(ls)

# ls.sort(reverse=True)

# print(ls)
# print(grads.count("A"))
# fruits = ["apple", "banana", "mango","orange"]
# print(fruits[len(fruits)-1])
# numbers = [10, 20, 30, 40, 50]
# numbers[2] = 355
# numbers.remove(40)
# numbers.insert(0,5)
# print(numbers)

# numbers = [10, 20, 30, 40, 50, 60, 70]

# print(numbers[: 3])
# print(numbers[4:])
# print(numbers[2: 5])
# numbers.sort(reverse=True)
# print(numbers)

# cart = ["laptop", "mouse", "keyboard"]
# cart.append("headphone")
# cart.remove("mouse")
# if("laptop" in cart):
#     print("Laptop is in the cart")
# else:
#     print("Laptop is not in the cart")

# print(len(cart))
# cart.sort()
# print(cart)

# marks = [78, 45, 89, 67, 92, 56]
# highest = max(marks)
# lowest = min(marks)
# total = sum(marks)
# average = total / len(marks)

# print("Highest:", highest)
# print("Lowest:", lowest)
# print("Total:", total)
# print("Average:", average)

# student = ("Kaifur", 21, "BCA", 7.05)
# name,age,course,cgpa = student

# print(name)
# print(student.count(21))

# numbers = [10, 20, 10, 30, 20, 40, 30, 50]

# unique = []

# for number in numbers:
#     if number not in unique:
#         unique.append(number)

# print(unique)

# print(list(set(numbers)))

# fruits = ["apple", "banana", "mango","orange"]
# print(fruits)
# print(fruits[0],fruits[-1])
# print(len(fruits))

# programmingLangueg=["HTML","CSS","JavaScripet"]
# programmingLangueg.append("python")
# programmingLangueg[1] = "React"
# programmingLangueg.remove("HTML")
# print(programmingLangueg)

# profile = ("name","age","city")

# for info in profile:
#     print(info)

# profile[1]="islampuer" 

# marks = [65, 80, 72, 90, 55]

# print(min(marks))
# print(max(marks))
# print(sum(marks))
# print(sum(marks) / len(marks))

student = ["maxi","kaif","saif","tiku","badshah"]

student.append("awais")
student[1] = "jilani"
student.pop(3)
for stu in student:
    print(stu)
print("maxi" in student)