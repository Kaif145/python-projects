import os

# f = open("simple.txt","a")
# data = f.read()
# print(data)
# data = f.read(5)
# print(data)
# line1 = f.readline()
# print(line1)
# line2 = f.readline()
# print(line2)
# data = f.write("is my instagram")



# os.remove("simple.txt")

# f = open("practice.txt", "w")

# f.write("Hi everyone\nwe are  lerning File I/O\nusing Java \ni like programming in java")


# word = "Java"
# with open("practice.txt","r") as f:
#     data =  f.read()

# new_data = data.replace("Java","Python")
# print(new_data)

# with open("practice.txt","w")as f:
#     f.write(new_data)


# f = open("practice2.txt","a")
# data = f.write("hey my is maxi  how can i help you\n now if you wanna know more about me  then call me on this number : 9002519463")

# with open("practice2.txt","w") as f:
#      f.write("Hey, my name is Maxi. how can i help you?\n")


# with open("practice2.txt","r") as f:
#      data= f.read()
# print(data)

# with open("practice2.txt","r") as f:
#     word = input()
#     data = f.read()
#     if(data.find(word) != -1):
#         print("Found")
#     else:
#         print("Not Found")

# def find_line():
#     with open("practice2.txt",'r') as f:
#         word = input()
#         line_count = 1
#         data = True
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print("fouded in line", line_count)
#                 return
#             line_count+=1
#     return -1
            
        
# print(find_line()) 

with open("practice2.txt","r")as f:
    s = f.read()
    count_even = 0
    numbers = [char for char in s if char.isdigit()]
    for num in numbers:
        if(int(num) % 2 == 0):
            count_even+=1

    print(count_even)



