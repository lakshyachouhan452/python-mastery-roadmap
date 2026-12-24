'''Task 8 — Expense tracker Medium

Store expenses in a CSV file containing the date, amount and category.
 Calculate total and category-wise expenses.'''
import os
from datetime import date
import pandas as pd


def add_expenses (amount,category="general"):
    new_row=pd.DataFrame([{
        "date":date.today().isoformat(),
        "amount":amount,
        "category":category
    }])
    write_header=not os.path.isfile('8.csv')

    new_row.to_csv("8.csv",mode='a',header=write_header,index=False)

def show_summary():
    df=pd.read_csv("8.csv")
    total = df["amount"].sum()
    by_category= df.groupby('category')['amount'].sum()
    
    print(f"Total Expenses: ₹{total}")
    print("\nCategory wise Breakdown")
    print(by_category)
add_expenses(5000,"rent")
add_expenses(3000,'food')
add_expenses(500)
show_summary()