# LSPViolated.java


from abc import ABC, abstractmethod
from typing import List


# Account interface
class Account(ABC):
    @abstractmethod
    def deposit(self, amount: float):
        pass

    @abstractmethod
    def withdraw(self, amount: float):
        pass


class SavingAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Savings Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Savings Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Savings Account!")


class CurrentAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Current Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Current Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Current Account!")


class FixedTermAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        raise NotImplementedError("Withdrawal not allowed in Fixed Term Account!")


class BankClient:
    def __init__(self, accounts: List[Account]):
        self.accounts = accounts

    def process_transactions(self):
        for account in self.accounts:
            account.deposit(1000)  # All accounts allow deposits

            # Incorrect assumption: all accounts support withdrawal (LSP violation)
            try:
                account.withdraw(500)
            except NotImplementedError as e:
                print(f"Exception: {e}")


def main():
    accounts: List[Account] = [
        SavingAccount(),
        CurrentAccount(),
        FixedTermAccount()
    ]

    client = BankClient(accounts)
    client.process_transactions()  # Exception occurs for FixedTermAccount


if __name__ == "__main__":
    main()




#####################-------lspfollowedwrongly--------########################

from abc import ABC, abstractmethod
from typing import List


# Account interface
class Account(ABC):
    @abstractmethod
    def deposit(self, amount: float):
        pass

    @abstractmethod
    def withdraw(self, amount: float):
        pass


class SavingAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Savings Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Savings Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Savings Account!")


class CurrentAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Current Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Current Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Current Account!")


class FixedTermAccount(Account):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        raise NotImplementedError("Withdrawal not allowed in Fixed Term Account!")


class BankClient:
    def __init__(self, accounts: List[Account]):
        self.accounts = accounts

    def process_transactions(self):
        for acc in self.accounts:
            acc.deposit(1000)

            # Explicit type checking (LSP workaround, not a fix)
            if isinstance(acc, FixedTermAccount):
                print("Skipping withdrawal for Fixed Term Account.")
            else:
                try:
                    acc.withdraw(500)
                except NotImplementedError as e:
                    print(f"Exception: {e}")


def main():
    accounts: List[Account] = [
        SavingAccount(),
        CurrentAccount(),
        FixedTermAccount()
    ]

    client = BankClient(accounts)
    client.process_transactions()


if __name__ == "__main__":
    main()



###############################-----------------------------------------##############################################


from abc import ABC, abstractmethod
from typing import List


# 1. DepositOnlyAccount interface: only allows deposits
class DepositOnlyAccount(ABC):
    @abstractmethod
    def deposit(self, amount: float):
        pass


# 2. WithdrawableAccount interface: allows deposits and withdrawals
class WithdrawableAccount(DepositOnlyAccount):
    @abstractmethod
    def withdraw(self, amount: float):
        pass


class SavingAccount(WithdrawableAccount):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Savings Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Savings Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Savings Account!")


class CurrentAccount(WithdrawableAccount):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Current Account. New Balance: {self.balance}")

    def withdraw(self, amount: float):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Withdrawn: {amount} from Current Account. New Balance: {self.balance}")
        else:
            print("Insufficient funds in Current Account!")


class FixedTermAccount(DepositOnlyAccount):
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount: float):
        self.balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.balance}")


class BankClient:
    def __init__(
        self,
        withdrawable_accounts: List[WithdrawableAccount],
        deposit_only_accounts: List[DepositOnlyAccount],
    ):
        self.withdrawable_accounts = withdrawable_accounts
        self.deposit_only_accounts = deposit_only_accounts

    def process_transactions(self):
        for acc in self.withdrawable_accounts:
            acc.deposit(1000)
            acc.withdraw(500)

        for acc in self.deposit_only_accounts:
            acc.deposit(5000)


def main():
    withdrawable_accounts: List[WithdrawableAccount] = [
        SavingAccount(),
        CurrentAccount(),
    ]

    deposit_only_accounts: List[DepositOnlyAccount] = [
        FixedTermAccount(),
    ]

    client = BankClient(withdrawable_accounts, deposit_only_accounts)
    client.process_transactions()


if __name__ == "__main__":
    main()



