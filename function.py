# def greet(name):
#     print("Hello ",name)

# greet("maxi")

# def add(a,b):
#     return(a+b)
# result = add(5,5)
# print(result)

# def square(num):
#     return(num*num)

# result = square(4)
# print(result)

# def isEven(num):
#     return num%2 == 0
      

# print(isEven(5))

# numbers = [2,3,4,5,6]


# def total_su(numbers):
#     totalSum = 0
#     for num in numbers:
#         totalSum+=num
#     return totalSum

# print(total_su(numbers))       # 20
# print(total_su([10, 20, 30]))   # 60
# print(total_su([]))  


# numbers = [2,3,4,5,6]
# even_num = 0
# def conunt_even(numbers):
#     global even_num
#     for num in numbers:
#         if num % 2 == 0:
#             even_num+=1
#     return even_num
# print(conunt_even(numbers))

# numbers = [1,2,3,4,5]
# start = 0
# total_sum = 0
# while start <= 2:
#     total_sum+= numbers[start]
#     start+=1

# print(total_sum)

# fibonachi
# n = 8
# a =0
# b=1

# for i in range(n):
#     print(a,end=" ")
#     next_num = a+b
#     a=b
#     b=next_num

# for i in  range(2,8,2):
#     print(i)

n = 5
factorial = 1
for num in range(1,n+1):
    factorial*=num

print(factorial)


