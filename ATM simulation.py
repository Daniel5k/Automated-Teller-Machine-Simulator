# Functions to create:
# balance
# Deposit
# Withdraw
# close: Stop the Loop
# Authenticate a user using his name and pin number



database = [
    {
    "name" : 'Daniel',
    "pin" : 1234,
    "starting_amount" : 0.00
    },
    {
    "name" : 'onyeka',
    "pin" : 1234,
    "starting_amount" : 0.00
    }
]


class ATM:
    def __init__(self):
        pass
    
    #method to created a new user
    def new_user(self):
        name = input("Enter a name for the account: ")
        pin = int(input("Enter a pin for the account: "))
        starting_amount = 0
        details = {
            'name': name,
            'pin': pin,
            'starting_amount': starting_amount
        }
        database.append(details)
        return 'New User Created'

    #method to authenticate the user
    def authenticate(self, name):
        # iteration = 0
        for account in range(len(database)):
            if database[account]['name'] == name:
                return database[account]
        return False
    
    def menuPage(self):
        print("Welcome to the ATM!")
        menuPage_option = ["Make Transaction", "Create an account", "Exit"]
        for index, value in enumerate(menuPage_option, start = 1):
            print(f"{index}. {value}")
        option = input("Choose an Option: ")
        if option == "1":
            self.atm_in_operation()

        elif option == "2":
            
            print(self.new_user())
        else:
            
            return False
        

    def balance(self, name):
        balance = self.authenticate(name)
        return f'{balance['name']}, You have {balance['starting_amount']} dollars in your account '
    
    def deposit(self, name, amount_in):
        balance = self.authenticate(name)
        balance['starting_amount'] += amount_in
        return f'{balance['name']}, you deposited {amount_in} in you account, your balance is {balance['starting_amount']}'
    def withdraw(self,name, amount_out):
        balance = self.authenticate(name)
        if amount_out > balance['starting_amount']:
            print("Insufficient Balance")
            self.atm_in_operation()
        else: 
            balance['starting_amount'] -= amount_out
            return f'Amount withdrawn is {amount_out}'
        

    def select_option(self):
        print("Welcome to your dashboard!")
        print("1. Check Balance \n2. Deposit \n3. Withdraw \n4. Exit \n ")
        chosen_option = input("Please choose an option: ")
        return chosen_option

    def atm_in_operation(self):
        
        
        name = input('Enter Account name: ')
        account_details = self.authenticate(name)
        if account_details:
            chosen_option = self.select_option()
            print(chosen_option)
            if chosen_option == "1":
                print('Checking balance.....')
                print(f' {self.balance(account_details['name'])}')
            elif chosen_option == "2":
                amount_to_deposit = int(input("Enter the amount to deposit: "))
                print(self.deposit(account_details['name'], amount_to_deposit))
                self.atm_in_operation()
            elif chosen_option == "3":
                amount_to_withdraw = int(input("Enter the amount to withdraw: "))
                self.withdraw(account_details['name'], amount_to_withdraw)
                print(f"You have successfully withdrawn {amount_to_withdraw} from your account")
                self.atm_in_operation()
            elif chosen_option == "4":
                print("logging off")
            else:
                print("Invalid option, try again!!")
                self.select_option()


user = ATM() 

user.menuPage()