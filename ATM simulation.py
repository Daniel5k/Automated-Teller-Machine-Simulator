# Functions to create:
# balance
# Deposit
# Withdraw
# close: Stop the Loop
# Authenticate a user using his name and pin number

database = {
       "100" : {
    "name" : 'Daniel',
    "pin" : 1234,
    "starting_amount" : 0.00},
    "101" : {
      "name" : 'Daniels',
    "pin" : 1224,
    "starting_amount" : 0.00  
    }
}

class Users:
    def __init__(self):
        self.user_details = [] 
    
    def new_user(self):
        while True:
            name = input("Enter a name for the account: ")
            if name in [x["name"] for x in database]:
                print("Account already existing!!")
            else: 
                pin = int(input('Enter a pin for the new account: '))
                user_details = {}            
                user_details['name'] = name
                user_details['pin'] = pin
                user_details['starting_amount'] = 0.00
                database.append(user_details)
                print(f'An account has been created for you {name}')
        
    def authenticate(self, name):
        user = self.user_details.get(name)
        print(user)
        # if x["name"] == "Daniel" and x["pin"] == 134:
        #     print(f'Welcome back, {x["name"]}')
        # else: 
        #     print("Invalid Login Details")
        pass


class ATM:

    def __init__(self,name,amount, money_in_account):
        self.name = name
        self.amount = amount
        self.money_in_account = money_in_account
        
    
    def balance(self):
        return f'{self.name}, You have {self.money_in_account} dollars in your account '
    
    def deposit(self, amount_in):
        self.money_in_account += amount_in
        return f'You deposited {amount_in} in you account your balance is {self.money_in_account}'
    def withdraw(self,amount_out):
        if amount_out > self.money_in_account:
            raise ValueError ("Insufficient Balance")
        else: 
            self.money_in_account -= amount_out
            return f'Amount withdrawn is {amount_out}'
user = ATM("Daniel", 100,200)


def select_option():
    print("Welcome to your dashboard!")
    print("1. Check Balance \n2. Deposit \n3. Withdraw \n4. Exit \n ")
    chosen_option = input("Please choose an option: ")
    return chosen_option

def atm_in_operation():
    if authenticate:
        chosen_option = select_option()
        print(chosen_option)
        if chosen_option == "1":
            print('Checking balance')
            print(f'Your balance is: {user.balance()}')
        elif chosen_option == "2":
            amount_to_deposit = int(input("Enter the amount to deposit: "))
            print(user.deposit(amount_to_deposit))
            print(f"You have successfully deposited {amount_to_deposit} into your account")
        elif chosen_option == "3":
            amount_to_withdraw = int(input("Enter the amount to withdraw: "))
            user.withdraw(amount_to_withdraw)
            print(f"You have successfully withdrawn {amount_to_withdraw} from your account")
        elif chosen_option == "4":
            print("logging off")
        else:
            print("Invalid option, try again!!")
            select_option()

def authenticate():
        username = input("Enter your account number: ")
        pin = int(input("Enter your PIN: "))
        if database[username]["pin"] == pin:
            print("Grant access")
            atm_in_operation()
            
        else:
            print("Invalid credentials")

def login_page():
    print("Welcome to the ATM!")
    print("Login")
    authenticate()

login_page()


