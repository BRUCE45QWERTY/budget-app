def add_expenses(expenses,descriptions,amount):
    expenses.append({"descriptions":descriptions,"amount":amount})
    print(f"added expense:{descriptions}  amount:{amount}")


def main():
    print("Welcome to budget app!")
    initial_budget=float(input("enter your initial budget :"))
    budget=initial_budget
    expenses= []

    while True:
        print("\nwhat would you like to do?")
        print("a.add expense")
        print("b.show budget details")
        print("c.exit")
        choice=input("Enter your choice as a,b or c")

        if choice=='a':
            descriptions=input("Enter expense description :")
            amount=float(input("Enter expense amount")) 
            add_expenses(expenses,descriptions,amount)
        elif choice=='b':
            print("you would like to buy:")
            expenses.append({"descriptions":descriptions,"amount":amount})
            for description in expenses['descriptions']:
                print(description)
        elif choice=='c':
            print("existing BUDGET APP,Good bye!")
            break
        else:
            print("INVALID SYNTAX")



if __name__ =="__main__":
  main()
