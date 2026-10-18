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


word = "Java"
with open("practice.txt","r") as f:
    data =  f.read()

new_data = data.replace("Java","Python")
print(new_data)

with open("practice.txt","w")as f:
    f.write(new_data)




