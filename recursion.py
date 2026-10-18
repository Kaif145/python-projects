# def printf(n):
#     if n==0:
#         return
    
#     printf(n-1)
#     print(n)

# printf(5)

# def factorial(n):
#     if n ==1 & n==0:
#         return 1
#     else :
#         # print(n)
#         return n * factorial(n-1)

# print(factorial(5))
total_sum = 0
def sum(n):
    global total_sum
    if n==0:
        return
    else :
        total_sum+=n
        sum(n-1)

sum(5)
print(total_sum)