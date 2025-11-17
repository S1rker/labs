class Account():
    def __init__(self,name,balance=0):
        # Initialize account with a name and an optional starting balance.
        # Use set_balance to ensure non-negative.
        self._account_name = name
        self._account_balance = balance
        self.set_balance(balance)
        

    def deposit(self, amount):
        # Adds only positive amounts to the account balance.
        # Returns True for a successful deposit, False for invalid amounts.
        if amount > 0:
            self._account_balance += amount
            return True
        else:
            return False
        
    def withdraw(self, amount):
        # Withdraw an amount only if it is positive and does not exceed the balance.
        # Returns True if withdrawal succeeded, False otherwise.
        if amount <= 0 or amount > self._account_balance:
            return False
        else:
            self._account_balance -= amount
            return True
        
    def get_balance(self):
        # Return the current numeric account balance.
        return self._account_balance
    
    def get_name(self):
        # Return the account holder's name.
        return self._account_name
    
    def set_balance(self, value):
        # Set a new balance. Negative values are normalized to 0.
        if value > 0:
            self._account_balance = value
        else:
            self._account_balance = 0

    def __str__(self):
        # Human-readable representation used by print() and str().
        return f'Account name = {self._account_name}, Account balance = {self._account_balance:.2f}'

    def set_name(self, value):
        # Change the account holder's name.
        self._account_name = value


class SavingAccount(Account):
    MINIMUM = 100
    RATE = 0.02

    def __init__(self,name):
        # Initialize saving account with the required minimum balance.
        super().__init__(name,self.MINIMUM)
        self._deposit_count = 0

    def apply_interest(self):
        # Apply interest to the current balance using the account RATE.
        # This performs an immediate multiplication.
        self._account_balance *= (1 + self.RATE)
        
    def deposit(self, amount):
        # If deposit succeeds, increment the successful-deposit counter.
        # Apply interest after 5 successful deposits.
        success = super().deposit(amount)
        if success:
            self._deposit_count += 1
            if self._deposit_count % 5 == 0:
                self.apply_interest()
        return success
        
    def withdraw(self, amount):
        # Allow withdrawal only if it doesn't drop the balance below the minimum.
        if not self._account_balance - amount < self.MINIMUM:
            return super().withdraw(amount)
            
    
    def set_balance(self, value):
        # Use base class enforcement for setting balance values.
        return super().set_balance(value)

    def __str__(self):
        # Reuse the base class string representation.
        return super().__str__()

if __name__ == '__main__':
    pass