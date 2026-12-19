# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 3 - Object-Oriented Programming in Python
# Question: 3.1 - Multi-Account Banking Application

import re
from datetime import datetime


class BankAccount:
    # Class variables
    total_accounts = 0
    interest_rate = 4.0            # annual interest rate in percent
    MIN_BALANCE = 500.0            # overdraft protection: balance can't fall below this
    _next_number = 100001

    def __init__(self, holder_name, opening_balance=0.0):
        self._account_number = f"AC{BankAccount._next_number}"   # protected
        BankAccount._next_number += 1
        self.holder_name = holder_name
        self.__balance = 0.0                                      # private
        self.transactions = []
        BankAccount.total_accounts += 1
        if opening_balance > 0:
            self.deposit(opening_balance, note="Opening balance")

    # ---------- encapsulated access ----------
    @property
    def account_number(self):
        return self._account_number

    def get_balance(self):
        return self.__balance

    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append((stamp, kind, amount, self.__balance, note))

    # ---------- operations ----------
    def deposit(self, amount, note="Deposit"):
        if amount <= 0:
            print("  Deposit amount must be positive.")
            return False
        self.__balance += amount
        self._log("CREDIT", amount, note)
        return True

    def withdraw(self, amount, note="Withdrawal"):
        if amount <= 0:
            print("  Withdrawal amount must be positive.")
            return False
        if self.__balance - amount < BankAccount.MIN_BALANCE:
            print(f"  Denied: balance cannot fall below minimum Rs. {BankAccount.MIN_BALANCE:.2f} "
                  f"(available to withdraw: Rs. {max(0, self.__balance - BankAccount.MIN_BALANCE):.2f})")
            return False
        self.__balance -= amount
        self._log("DEBIT", amount, note)
        return True

    def transfer(self, other, amount):
        if other is self:
            print("  Cannot transfer to the same account.")
            return False
        if self.withdraw(amount, note=f"Transfer to {other.account_number}"):
            other.deposit(amount, note=f"Transfer from {self.account_number}")
            return True
        return False

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12   # one month
        if interest > 0:
            self.__balance += interest
            self._log("CREDIT", round(interest, 2), "Monthly interest")
        return interest

    def print_statement(self):
        print(f"\nStatement for {self.account_number} ({self.holder_name})")
        print(f"{'Date/Time':<21}{'Type':<8}{'Amount':>12}{'Balance':>14}  Note")
        print("-" * 75)
        for stamp, kind, amt, bal, note in self.transactions:
            print(f"{stamp:<21}{kind:<8}{amt:>12.2f}{bal:>14.2f}  {note}")
        print(f"Current balance: Rs. {self.__balance:.2f}")

    # ---------- class & static methods ----------
    @classmethod
    def update_interest_rate(cls, new_rate):
        if 0 <= new_rate <= 20:
            cls.interest_rate = new_rate
            return True
        return False

    @staticmethod
    def is_valid_account_number(number):
        """Valid format: 'AC' followed by exactly 6 digits."""
        return bool(re.fullmatch(r"AC\d{6}", number))

    def __str__(self):
        return f"{self.account_number} | {self.holder_name:<15} | Rs. {self.__balance:,.2f}"


def read_amount(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        print("  Please enter a valid number.")
        return None


def find_account(accounts, prompt="Account number: "):
    number = input(prompt).strip().upper()
    if not BankAccount.is_valid_account_number(number):
        print("  Invalid account number format (expected AC + 6 digits).")
        return None
    acc = accounts.get(number)
    if acc is None:
        print("  Account not found.")
    return acc


def main():
    accounts = {}
    while True:
        print("\n===== BANK MENU =====")
        print("1. Create account      2. Deposit        3. Withdraw")
        print("4. Transfer            5. Check balance  6. Statement")
        print("7. List all accounts   8. Change interest rate")
        print("9. Add monthly interest to an account    0. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            name = input("Account holder name: ").strip()
            opening = read_amount("Opening deposit (min 500): ")
            if not name or opening is None:
                continue
            if opening < BankAccount.MIN_BALANCE:
                print(f"  Opening deposit must be at least Rs. {BankAccount.MIN_BALANCE:.0f}.")
                continue
            acc = BankAccount(name, opening)
            accounts[acc.account_number] = acc
            print(f"  Account created: {acc.account_number}")
        elif choice in ("2", "3", "5", "6", "9"):
            acc = find_account(accounts)
            if acc is None:
                continue
            if choice == "2":
                amt = read_amount("Amount to deposit: ")
                if amt is not None and acc.deposit(amt):
                    print(f"  New balance: Rs. {acc.get_balance():.2f}")
            elif choice == "3":
                amt = read_amount("Amount to withdraw: ")
                if amt is not None and acc.withdraw(amt):
                    print(f"  New balance: Rs. {acc.get_balance():.2f}")
            elif choice == "5":
                print(f"  Balance: Rs. {acc.get_balance():.2f}")
            elif choice == "6":
                acc.print_statement()
            else:
                i = acc.add_interest()
                print(f"  Interest credited: Rs. {i:.2f} at {BankAccount.interest_rate}% p.a.")
        elif choice == "4":
            src = find_account(accounts, "From account: ")
            dst = find_account(accounts, "To account  : ") if src else None
            if src and dst:
                amt = read_amount("Amount to transfer: ")
                if amt is not None and src.transfer(dst, amt):
                    print("  Transfer successful.")
        elif choice == "7":
            print(f"\nTotal accounts: {BankAccount.total_accounts}  |  "
                  f"Interest rate: {BankAccount.interest_rate}%")
            for acc in accounts.values():
                print(" ", acc)
        elif choice == "8":
            rate = read_amount("New interest rate (%): ")
            if rate is not None:
                if BankAccount.update_interest_rate(rate):
                    print(f"  Interest rate updated to {rate}%")
                else:
                    print("  Rate must be between 0 and 20.")
        elif choice == "0":
            print("Thank you for banking with us!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
