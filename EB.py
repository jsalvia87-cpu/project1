def calculate_eb_bill(units):
    # Initialize basic charge and fixed charge
    charge = 0.0
    fixed_charge = 50.0
    
    # Input validation for negative numbers
    if units < 0:
        return "Invalid units entered. Units cannot be negative."
        
    # Slab 1: First 100 units
    if units <= 100:
        charge = units * 1.50
    # Slab 2: 101 to 200 units
    elif units <= 200:
        charge = (100 * 1.50) + ((units - 100) * 2.50)
    # Slab 3: 201 to 300 units
    elif units <= 300:
        charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)
    # Slab 4: Above 300 units
    else:
        charge = (100 * 1.50) + (100 * 2.50) + (100 * 4.00) + ((units - 300) * 5.00)
        
    total_bill = charge + fixed_charge
    return total_bill

# Main program block to interact with the user
try:
    consumed_units = float(input("Enter the total units consumed: "))
    bill_amount = calculate_eb_bill(consumed_units)
    
    if isinstance(bill_amount, str):
        print(bill_amount)
    else:
        print("\n--- EB BILL RECEIPT ---")
        print(f"Units Consumed : {consumed_units}")
        print(f"Fixed Charges  : ₹50.00")
        print(f"Total Amount   : ₹{bill_amount:.2f}")
        print("-----------------------")
        
except ValueError:
    print("Error: Please enter a valid numerical value for units.")
