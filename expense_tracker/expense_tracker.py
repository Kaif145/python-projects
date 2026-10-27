
menus = ["Add Expense","View All Expenses","Show Total Spending","Search by Category","Exit"]

#print(len(manus))
expenses = []

def add_expense():
    title = input("Enter your Expenses title : ")
    amount = int(input("Enter your amount   "))
    catogory = input("Enter your cartogory  ")
    date = input("inter you date    ",)
    expenses.append({"title":title,"amount":amount,"catogory":catogory,"date":date})
    print("expenses added")

def total_bill():
    total = 0
    for bill in expenses:
        total+= bill["amount"]
    print("Total spending: ",total)

def search_catogore(catogore):
    for cato in expenses:
        if(cato["catogory"] == catogore):
            print(cato)

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")

    for i in range(len(menus)):
        print(f"{i + 1}. {menus[i]}")

    option = int(input("Enter your choice: "))

    if option == 1:
        add_expense()

    elif option == 2:
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            for expense in expenses:
                print(expense)

    elif option == 3:
        total_bill()

    elif option == 4:
        catogore = input("Catogori : ")
        search_catogore(catogore)

    elif option == 5:
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please select 1-5.")

 

