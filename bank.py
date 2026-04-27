import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime
import uuid

# ===================== DATA =====================
accounts = {}
transactions = []

ACC_FILE = "accounts.csv"
TXN_FILE = "transactions.csv"

# ===================== ACCOUNT CLASS =====================
class Account:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = str(acc_no)
        self.name = name
        self.acc_type = acc_type
        self.balance = float(balance)
        self.created_on = datetime.now().strftime("%Y-%m-%d")

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient Balance")
        self.balance -= amount

# ===================== TRANSACTION CLASS =====================
class Transaction:
    def __init__(self, acc_no, txn_type, amount):
        self.txn_id = str(uuid.uuid4())[:8]
        self.acc_no = acc_no
        self.txn_type = txn_type
        self.amount = amount
        self.time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ===================== FILE HANDLING =====================
def save_data():
    acc_data = []
    for a in accounts.values():
        acc_data.append([a.acc_no, a.name, a.acc_type, a.balance])
    pd.DataFrame(acc_data, columns=["Acc", "Name", "Type", "Balance"]).to_csv(ACC_FILE, index=False)

    txn_data = []
    for t in transactions:
        txn_data.append([t.txn_id, t.acc_no, t.txn_type, t.amount, t.time])
    pd.DataFrame(txn_data, columns=["ID", "Acc", "Type", "Amount", "Time"]).to_csv(TXN_FILE, index=False)


def load_data():
    if os.path.exists(ACC_FILE):
        df = pd.read_csv(ACC_FILE)
        for _, row in df.iterrows():
            accounts[str(row["Acc"])] = Account(row["Acc"], row["Name"], row["Type"], row["Balance"])

    if os.path.exists(TXN_FILE):
        df = pd.read_csv(TXN_FILE)
        for _, row in df.iterrows():
            t = Transaction(row["Acc"], row["Type"], row["Amount"])
            t.time = row["Time"]
            transactions.append(t)

# ===================== OPERATIONS =====================
def create_account():
    acc = input("Account No: ")
    name = input("Name: ")
    typ = input("Type: ")
    bal = float(input("Balance: "))

    if acc in accounts:
        print("Account already exists!")
        return

    accounts[acc] = Account(acc, name, typ, bal)
    print("Account Created!")

def deposit():
    acc = input("Account No: ")
    amt = float(input("Amount: "))

    if acc not in accounts:
        print("Account not found")
        return

    accounts[acc].deposit(amt)
    transactions.append(Transaction(acc, "Deposit", amt))
    print("Deposited!")

def withdraw():
    acc = input("Account No: ")
    amt = float(input("Amount: "))

    if acc not in accounts:
        print("Account not found")
        return

    try:
        accounts[acc].withdraw(amt)
        transactions.append(Transaction(acc, "Withdraw", amt))
        print("Withdrawn!")
    except Exception as e:
        print(e)

def transfer():
    a1 = input("From: ")
    a2 = input("To: ")
    amt = float(input("Amount: "))

    if a1 not in accounts or a2 not in accounts:
        print("Invalid accounts")
        return

    try:
        accounts[a1].withdraw(amt)
        accounts[a2].deposit(amt)
        transactions.append(Transaction(a1, "Transfer Out", amt))
        transactions.append(Transaction(a2, "Transfer In", amt))
        print("Transfer Done!")
    except Exception as e:
        print(e)

def view_accounts():
    for a in accounts.values():
        print(a.acc_no, a.name, a.acc_type, a.balance)

def search():
    name = input("Enter name: ")
    for a in accounts.values():
        if name.lower() in a.name.lower():
            print(a.acc_no, a.name, a.balance)

def view_transactions():
    for t in transactions:
        print(t.txn_id, t.acc_no, t.txn_type, t.amount, t.time)

def stats():
    if not accounts:
        return
    balances = np.array([a.balance for a in accounts.values()])
    print("Total:", balances.sum())
    print("Average:", balances.mean())

def chart():
    names = [a.name for a in accounts.values()]
    balances = [a.balance for a in accounts.values()]
    plt.bar(names, balances)
    plt.title("Balances")
    plt.show()

# ===================== MAIN =====================
load_data()

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer")
    print("5.View 6.Search 7.Transactions 8.Stats 9.Chart 10.Exit")

    ch = input("Choice: ")

    if ch == "1":
        create_account()
    elif ch == "2":
        deposit()
    elif ch == "3":
        withdraw()
    elif ch == "4":
        transfer()
    elif ch == "5":
        view_accounts()
    elif ch == "6":
        search()
    elif ch == "7":
        view_transactions()
    elif ch == "8":
        stats()
    elif ch == "9":
        chart()
    elif ch == "10":
        save_data()
        print("Saved & Exiting")
        break
    else:
        print("Invalid choice")