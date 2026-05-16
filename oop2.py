class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.Account=acc
    def debit(self, amount):
        self.balance -= amount
        print("RS",amount,"debitated")
        print("Total Balance= ",self.get_balance())
    def credit(self, amount):
        self.balance += amount
        print("rs", amount,"Credited")
        print("total balance= ",self.get_balance())
    def get_balance(self):
        return self.balance
Acc1=Account(10000,1235)  
Acc1.debit(1000)
Acc1.credit(500)   
