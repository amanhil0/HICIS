# week9.py

def safe_input():
    try:
        qty = float(input("Enter qty: "))
        if qty < 0:
            raise ValueError("Negative not allowed")
        return qty
    except ValueError as e:
        print("Error:", e)

q = safe_input()