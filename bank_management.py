import mysql.connector

class BankManagement:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(user="root",password="root",host="localhost",database="bank_management")
            print(self.con)
        except:
            print("Failed to connect")

    def create(self,name,account_type,phone,balance):
        try:
            cursor=self.con.cursor()
            query="insert into accounts(customer_name,account_type,phone,balance)values(%s,%s,%s,%s)"
            data=(name,account_type,phone,balance)
            cursor.execute(query,data)
            self.con.commit()

        except:
            print("Failed to create new account")

    def read(self):
        try:
            cursor=self.con.cursor()
            query="select * from accounts"
            cursor.execute(query)
            a=cursor.fetchall()
            if a:
                for row in a:
                    print(row)
            else:
                print("Error:No Data Found")
        except:
            print("Failed to read")

    def retrieve(self,account_id):
        try:
            cursor=self.con.cursor()
            query="select * from accounts where account_id=%s"
            data=(account_id,)
            cursor.execute(query,data)
            a=cursor.fetchone()

            if a:
                for row in a:
                    print(row)
            else:
                print("No records found")
        except:
            print("Failed to read")

    def deposit(self,account_id,amount):
        try:
            if amount<0:
                print("Negative amount not allowed")
                return
            cursor=self.con.cursor()
            query="update accounts set balance=balance+%s where account_id=%s"
            data=(amount,account_id,)
            cursor.execute(query,data)
            self.con.commit()

            if cursor.rowcount>0:
                print("Amount Deposited Successfully")
            else:
                print("Account not found")
        except:
            print("Failed to Deposit")

    def withdraw(self,account_id,amount):
        try:
            if amount<0:
                print("Negative amount not allowed")
                return
            cursor=self.con.cursor()
            query="update accounts set balance=balance-%s where account_id=%s"
            data=(amount,account_id,)
            cursor.execute(query,data)
            self.con.commit()

            if cursor.rowcount>0:
                print("Amount withdrawed Successfully")
            else:
                print("Insufficient balance")
        except:
            print("Failed to Withdraw")

    def delete(self,account_id):
        try:
            cursor=self.con.cursor()
            query="delete from accounts where account_id=%s"
            data=(account_id,)
            cursor.execute(query,data)
            if cursor.rowcount>0:
                print("Account Deleted Successfully")
            else:
                print("No Account Found")
        except:
            print("Failed to delete")

    def summary(self):
        try:
            cursor=self.con.cursor()
            query="select count(*),sum(balance) from accounts"
            cursor.execute(query)
            a=cursor.fetchone()
            if a:
                for row in a:
                    print(row)
        except:
            print("Failed to get summary")

b=BankManagement()

while(1):
    print("-- BANK MANAGEMENT --")
    print("1.Create Account")
    print("2.View All Accounts")
    print("3.Search Account")
    print("4.Deposit Amount")
    print("5.Withdraw Amount")
    print("6.Delete Account")
    print("7.Account Summary")
    print("8.Exit")

    ch=int(input("Enter your choice:"))
    if ch==1:
        name = input("Enter the customer name:")
        account_type = input("Enter your account type:")
        phone = input("Enter your phone number:")
        balance = float(input("Enter your bank balance:"))

        if balance < 0:
            print("Error:Negative Balance is not allowed")

        b.create(name,account_type,phone,balance)
    elif ch==2:
        b.read()
    elif ch==3:
        account_id=int(input("Enter account id:"))
        b.retrieve(account_id)
    elif ch==4:
        account_id=int(input("Enter the account id:"))
        amount=int(input("Enter the amount to deposit:"))
        b.deposit(account_id,amount)
    elif ch==5:
        account_id = int(input("Enter the account id:"))
        amount = int(input("Enter the amount to withdraw:"))
        b.withdraw(account_id, amount)
    elif ch==6:
        account_id=int(input("Enter the account id:"))
        b.delete(account_id)
    elif ch==7:
        b.summary()
    elif ch==8:
        exit()
    else:
        print("Invalid Choice")