class BankAccount :
    def __init__(self,first_name, last_name, account_id, account_type, pin, balance) :
        self.first_name = first_name
        self.last_name = last_name
        self.account_id = account_id
        self.account_type = account_type
        self.pin = pin
        self.balance = balance
    
    def deposit(self, amount) :
        self.amount = amount
        if amount > 0 :
            self.balance = amount + self.balance
            return self.balance
      
    def withdraw(self, amount) :
        self.amount = amount
        if self.balance > amount :
            self.balance = self.balance - amount
            return self.balance
        
    def display_balance(self) :
        print("Your Balanced : " + str(self.balance))

dandy = BankAccount('Dandy','Pradana',72946729,'Student Card',123456,200)
dandy.deposit(25)
dandy.withdraw(50)
dandy.display_balance()
    