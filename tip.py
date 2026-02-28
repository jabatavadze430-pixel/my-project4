# tip.py

def main():
    # Get input from user
    price = input("Enter price: ")      # e.g., $50.00
    tip_percent = input("Enter tip: ")  # e.g., 15%

    # Convert strings to floats
    price_float = dollars_to_float(price)
    tip_float = percent_to_float(tip_percent)

    # Calculate tip
    tip_amount = price_float * tip_float

    # Print result rounded to 2 decimals
    print(f"${tip_amount:.2f}")


def dollars_to_float(d):
    return float(d.replace("$", ""))


def percent_to_float(p):
    return float(p.replace("%", "")) / 100


if __name__ == "__main__":
    main()