# Bank Atm mini project

import time
class InvalidAmountException(Exception):
    def __init__(self,msg):
        self.msg = msg

class BankATM:
    bank = 'KLE Bank'

    def __init__(self, holder_name, pin = 1234, balance = 10000):
        self.holder_name = holder_name
        self.__pin = pin
        self.__balance = balance
        self.stmt_file =  'statement.txt'

    def validate_pin(self):
        attempts = 3

        while attempts > 0:
            try:
                entered_pin = int(input('\nEnter your 4-digit ATM PIN:'))
                print('Validating PIN.. Please wait..')
                time.sleep(2)

                if entered_pin == self.__pin:
                    print(f'Dear {self.holder_name}, Welcome to {BankATM.bank}!')
                    return True

                else:
                    attempts -= 1
                    print(f'Incorrect PIN! Attempts left: {attempts}')

            except ValueError:
                attempts -= 1
                print(f'Invalid input! Enter digits only. Attempts left:{attempts}')

        print('\nCard Blocked due to 3 wrong attempts! Contact Home Branch..')
        return False

    def log_transaction(self,message):
        with open(self.stmt_file,'a') as f:
            f.write(message + '\n')

    def check_balance(self):
        print(f'\nAvailable Balance: {self.__balance}')

    def deposit(self):
        try:
            amt = int(input('\nenter amount to be deposited(multiples of 100):'))

            if amt <=0 or amt % 100 !=0:
                raise InvalidAmountException('Please enter valid amount in multiples of 100!')

            print(f'Rs.{amt} deposited successfully!')
            self.__balance += amt
            self.check_balance()
            self.log_transaction(f'Deposited : +Rs.{amt} | Bal:Rs.{self.__balance}')

        except InvalidAmountException as e:
            print(f'Transaction Failed: {e.msg}')

        except ValueError:
            print('Transaction Failed: Please enter a valid numeric amount!')

    def withdrow(self):
        try:
            amt = int(input('\nenter amount to be withdrown(multiples of 100):'))

            if amt <=0 or amt % 100 !=0:
                raise InvalidAmountException('Enter a positive amount in multiples of 100!')

            if amt > self.__balance:
                raise InvalidAmountException('Insufficient Balance!')

            print('Processing cash.. Please wait..')
            time.sleep(3)
            self.__balance -= amt
            print(f'Please collect your cash : Rs.{amt}')
            self.check_balance()
            self.log_transaction(f'Withdrown : -Rs.{amt} | Bal:Rs.{self.__balance}')

        except InvalidAmountException as e:
            print(f'Transaction Failed: {e.msg}')

        except ValueError:
            print('Transaction Failed: Please enter a valid numeric amount!')

    def mini_statement(self):
        print('\nGenerating Mini Statenebt..')
        time.sleep(3)

        try:
            print('=========== MINI STATEMENT =============')
            with open(self.stmt_file, 'r') as f:
                records = f.readlines()
                if not records:
                    print('No transaction found yet.')
                else:
                    for line in records[-5:]:
                        print(line.strip())

        except FileNotFoundError:
            print('No transaction found yet.')
        print('=========================================')

    def change_pin(self):
        try:
            old_pin = int(input('\nEnter currect PIN:'))

            if old_pin != self.__pin:
                print('Current PIN does not match!')
                return

            new_pin = int(input('enter new 4-digit PIN:'))
            confirm_pin = int(input('Confirm new 4-digit PIN:'))

            if new_pin == confirm_pin and 1000 <= new_pin <=9999:
                self.__pin = new_pin
                print('PIN changed successfully!')
            else:
                print('PIN mismatch or invalid 4-digit format!')

        except ValueError:
            print('PIN must contain digit only!')

    def start(self):
        print('=================================')
        print(f'  WELCOME TO {BankATM.bank} ATM  ')
        print('=================================')

        if not self.validate_pin():
            return

        while True:
            print('\n--- SELECT AN OPTION ---')
            print('1. Balance Enquiry')
            print('2. Deposit Cash')
            print('3. Withdrow Cash')
            print('4. Mini Statement')
            print('5. Change PIN')
            print('6. Exit')

            choice = int(input('\nEnter your choice (1-6): '))

            match choice:
                case 1: self.check_balance()
                case 2: self.deposit()
                case 3: self.withdrow()
                case 4: self.mini_statement()
                case 5: self.change_pin()
                case 6: print(f'Thank you for banking with {BankATM.bank}!');break

                case _: print('Invalid choice! Please select 1 to 6.')


# main section
atm = BankATM('Swati',pin = 1234, balance = 10000)
atm.start()

    
