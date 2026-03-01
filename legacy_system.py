import datetime

def calculate_discount(total):
    """Calculates discount based on business rules."""
    # Logic separated into a dedicated function [cite: 140, 143]
    if total > 1000:
        return total * 0.1
    return 0

def get_user_input():
    """Handles input and ensures valid data entry."""
    total = 0
    while True:
        try:
            item_input = input("Enter item price (or 'q' to quit): ")
            if item_input.lower() == 'q':
                break
            # Adding basic error handling [cite: 139]
            price = float(item_input)
            total += price
        except ValueError:
            print("Invalid input. Please enter a number.")
    return total

def display_receipt(name, total, discount, final):
    """Prints a formatted receipt for the customer."""
    print("\n" + "="*30)
    print(f"Customer Name: {name}")
    print(f"Total Amount:  {total:.2f}")
    print(f"Discount:      {discount:.2f}")
    print(f"Final Total:   {final:.2f}")
    print(f"Date/Time:     {datetime.datetime.now()}")
    print("="*30)

def main():
    print("Welcome to the Improved Shop System")
    customer_name = input("Enter customer name: ")
    
    # Process logic
    bill_total = get_user_input()
    discount_amount = calculate_discount(bill_total)
    final_bill = bill_total - discount_amount
    
    # Display results
    display_receipt(customer_name, bill_total, discount_amount, final_bill)

if __name__ == "__main__":
    main()