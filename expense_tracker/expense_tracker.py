
manus = ["Add Expense","View All Expenses","Show Total Spending","Search by Category","Exit"]

#print(len(manus))
expense = []
def add_expense():
    title = input("Enter your Expenses title : ")
    amount = input("Enter your amount   ")
    catogory = input("Enter your cartogory  ")
    date = input("inter you date    ",)
    expense.append({"title":title,"amount":amount,"catogory":catogory,"date":date})
i = 0
while(i<len(manus)):
    print(f"{i+1}. {manus[i]}")
    i+=1

option  = int(input("Enter your choice: "))
if(option == 1):
    add_expense()
    print(expense[0])

