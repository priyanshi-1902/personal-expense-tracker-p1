from genericpath import exists
import sqlite3
c=sqlite3.connect("expenses.db")
cur=c.cursor()
choice = input("enter youur choice: \n 1. Add expense \n 2. View expenses \n 3. do you want to delete the previous data from the table: \n 4. want to see the total expenses in each category: \n 5. exit: ")
cur.execute("CREATE TABLE if not exists expenses(category TEXT, expense_name TEXT, expense_amount INT, expense_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
if choice == "1":
    cat=input("Enter the expense category: ")
    exp=input("Enter the expense name: ")
    amt=int(input("Enter the expense amount: "))
    time= input("Enter the expense date (YYYY-MM-DD): ")
    cur.execute("INSERT INTO expenses (category, expense_name, expense_amount, expense_date) VALUES (?, ?, ?, ?)", (cat, exp, amt, time))
    c.commit()
    c2=input("Do you want to add another expense? (y/n): ")
    while c2.lower() == "y":
        cat=input("Enter the expense category: ")
        exp=input("Enter the expense name: ")
        amt=int(input("Enter the expense amount: "))
        time= input("Enter the expense date (YYYY-MM-DD): ")
        cur.execute("INSERT INTO expenses (category, expense_name, expense_amount, expense_date) VALUES (?, ?, ?, ?)", (cat, exp, amt, time))
        c.commit()
        c2=input("Do you want to add another expense? (y/n): ")
elif choice == "2":
    cur.execute("SELECT * FROM expenses")
    rows = cur.fetchall()
    if len(rows) == 0:
        print("No expenses found.")
    else:
        for row in rows:
                print(row)
elif choice == "3":
    cur.execute("DELETE FROM expenses")
    c.commit()      
elif choice == "4":
    cur.execute("SELECT category, SUM(expense_amount) FROM expenses GROUP BY category")
    rows = cur.fetchall()
    for row in rows:
        print(f"Category: {row[0]}, Total Expense: {row[1]}")
elif choice == "5":
    print("Exiting the program.")                
c.close()