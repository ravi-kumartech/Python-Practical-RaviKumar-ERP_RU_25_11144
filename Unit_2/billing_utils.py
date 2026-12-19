# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.1 - Helper module (billing_utils.py)

GST_RATE = 0.18

# Tiered discount: (minimum subtotal, discount rate)
DISCOUNT_TIERS = ((5000, 0.15), (2000, 0.10), (1000, 0.05), (0, 0.0))


def get_discount_rate(subtotal):
    """Return the discount rate for a subtotal using the tier table."""
    for minimum, rate in DISCOUNT_TIERS:
        if subtotal >= minimum:
            return rate
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def money(value):
    return f"Rs. {value:,.2f}"


def build_inventory():
    """Nested dictionary: code -> {name, price, stock, category}."""
    return {
        "P101": {"name": "Notebook (200 pg)", "price": 60.0, "stock": 100, "category": "Stationery"},
        "P102": {"name": "Gel Pen Pack", "price": 120.0, "stock": 60, "category": "Stationery"},
        "P201": {"name": "USB Flash Drive 64GB", "price": 550.0, "stock": 25, "category": "Electronics"},
        "P202": {"name": "Wireless Mouse", "price": 799.0, "stock": 15, "category": "Electronics"},
        "P301": {"name": "Basmati Rice 5kg", "price": 620.0, "stock": 30, "category": "Grocery"},
        "P302": {"name": "Olive Oil 1L", "price": 899.0, "stock": 12, "category": "Grocery"},
        "P401": {"name": "Cotton T-Shirt", "price": 499.0, "stock": 40, "category": "Apparel"},
    }
