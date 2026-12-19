# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu               # custom module

PROMO_CATEGORIES = {"Electronics", "Apparel"}   # set of promotional categories


def show_inventory(inventory):
    print(f"\n{'Code':<7}{'Item':<24}{'Category':<13}{'Price':>10}{'Stock':>7}")
    print("-" * 61)
    for code, info in inventory.items():
        print(f"{code:<7}{info['name']:<24}{info['category']:<13}"
              f"{info['price']:>10.2f}{info['stock']:>7}")


def add_to_cart(inventory, cart):
    code = input("Item code: ").strip().upper()
    if code not in inventory:
        print("  No such item code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        return
    already = sum(q for c, q in cart if c == code)
    if qty <= 0:
        print("  Quantity must be positive.")
    elif qty + already > inventory[code]["stock"]:
        print(f"  Only {inventory[code]['stock'] - already} more in stock.")
    else:
        cart.append((code, qty))          # cart is a list of (code, qty)
        print(f"  Added {qty} x {inventory[code]['name']}")


def show_cart(inventory, cart):
    if not cart:
        print("  Cart is empty.")
        return
    for i, (code, qty) in enumerate(cart, start=1):
        item = inventory[code]
        print(f"  {i}. {item['name']} x {qty} = {bu.money(item['price'] * qty)}")


def remove_from_cart(inventory, cart):
    show_cart(inventory, cart)
    if not cart:
        return
    try:
        idx = int(input("Remove which line number? ")) - 1
        removed = cart.pop(idx)
        print("  Removed", removed)
    except (ValueError, IndexError):
        print("  Invalid line number.")


def checkout(inventory, cart):
    if not cart:
        print("  Cart is empty, nothing to bill.")
        return
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    rate = bu.get_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    grand_total = math.ceil(taxable + gst)      # round up to the next rupee

    # Set operations on categories
    purchased = {inventory[c]["category"] for c, _ in cart}
    promo_bought = purchased & PROMO_CATEGORIES
    promo_missed = PROMO_CATEGORIES - purchased
    all_seen = purchased | PROMO_CATEGORIES

    now = datetime.datetime.now()
    print("\n" + "=" * 61)
    print("                 RETAIL STORE - TAX INVOICE")
    print(f"  Date/Time : {now.strftime('%d-%b-%Y %H:%M:%S')}")
    print(f"  Invoice # : INV{now.strftime('%Y%m%d%H%M%S')}")
    print("=" * 61)
    print(f"{'Item':<24}{'Qty':>5}{'Rate':>10}{'Amount':>14}")
    print("-" * 61)
    for code, qty in cart:
        it = inventory[code]
        print(f"{it['name']:<24}{qty:>5}{it['price']:>10.2f}{it['price'] * qty:>14.2f}")
    print("-" * 61)
    print(f"{'Subtotal':<43}{subtotal:>18.2f}")
    print(f"{f'Discount ({rate * 100:.0f}%)':<43}{'-' + format(discount, '.2f'):>18}")
    print(f"{f'GST ({bu.GST_RATE * 100:.0f}%)':<43}{gst:>18.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<43}{grand_total:>18.2f}")
    print("=" * 61)
    print("Categories purchased        :", sorted(purchased))
    print("Promo categories bought     :", sorted(promo_bought) or "none")
    print("Promo categories not bought :", sorted(promo_missed) or "none")
    print("All categories (union)      :", sorted(all_seen))

    for code, qty in cart:                       # update stock after sale
        inventory[code]["stock"] -= qty
    cart.clear()


def main():
    inventory = bu.build_inventory()
    cart = []
    while True:
        print("\n--- RETAIL BILLING MENU ---")
        print("1. View inventory\n2. Add item to cart\n3. View cart")
        print("4. Remove item from cart\n5. Checkout & print invoice\n0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            show_inventory(inventory)
        elif choice == "2":
            add_to_cart(inventory, cart)
        elif choice == "3":
            show_cart(inventory, cart)
        elif choice == "4":
            remove_from_cart(inventory, cart)
        elif choice == "5":
            checkout(inventory, cart)
        elif choice == "0":
            print("Thank you!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
