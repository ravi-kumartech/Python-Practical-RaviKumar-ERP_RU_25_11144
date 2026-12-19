# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when the square root of a negative number is requested."""

    def __init__(self, value):
        super().__init__(f"Cannot take square root of negative number {value}")
        self.value = value


history = []                                  # in-memory log of valid calculations
stats = {"attempts": 0, "success": 0, "errors": 0}

BINARY_OPS = {"1": ("Addition", "+"), "2": ("Subtraction", "-"),
              "3": ("Multiplication", "*"), "4": ("Division", "/"),
              "5": ("Power", "^")}
UNARY_OPS = {"6": "Square root", "7": "Natural log (ln)", "8": "Log base 10",
             "9": "sin (degrees)", "10": "cos (degrees)", "11": "tan (degrees)"}


def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        return a / b                          # may raise ZeroDivisionError
    if choice == "5":
        return a ** b                         # may raise OverflowError
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError(a)
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)                    # ValueError for a <= 0
    if choice == "8":
        return math.log10(a)
    if choice == "9":
        return math.sin(math.radians(a))
    if choice == "10":
        return math.cos(math.radians(a))
    if choice == "11":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


def show_menu():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    for k, (name, _) in BINARY_OPS.items():
        print(f"{k:>2}. {name}")
    for k, name in UNARY_OPS.items():
        print(f"{k:>2}. {name}")
    print("12. Show history\n 0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Calculator closed.")
            break
        if choice == "12":
            print("\nHistory:")
            if not history:
                print("  (empty)")
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h['expr']} = {h['result']}")
            continue
        if choice not in BINARY_OPS and choice not in UNARY_OPS:
            print("  Invalid choice.")
            continue

        stats["attempts"] += 1
        try:
            a = float(input("Enter number: "))
            b = float(input("Enter second number: ")) if choice in BINARY_OPS else None
            result = calculate(choice, a, b)
        except NegativeSqrtError as e:
            stats["errors"] += 1
            print("  Math error:", e)
        except ZeroDivisionError:
            stats["errors"] += 1
            print("  Error: division by zero is not allowed.")
        except OverflowError:
            stats["errors"] += 1
            print("  Error: result is too large to represent.")
        except ValueError as e:
            stats["errors"] += 1
            print("  Invalid input / domain error:", e)
        else:                                   # runs only when no exception occurred
            stats["success"] += 1
            if choice in BINARY_OPS:
                expr = f"{a} {BINARY_OPS[choice][1]} {b}"
            else:
                expr = f"{UNARY_OPS[choice]}({a})"
            history.append({"expr": expr, "result": round(result, 8)})
            print(f"  Result: {round(result, 8)}")
        finally:                                # always runs
            print(f"  [Audit] attempts={stats['attempts']}  "
                  f"successful={stats['success']}  failed={stats['errors']}  "
                  f"history entries={len(history)}")


if __name__ == "__main__":
    main()
