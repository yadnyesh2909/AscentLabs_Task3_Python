
# TASK 3: TIP & SPLIT CALCULATOR

# Function to calculate tip
def calculate_tip(bill, percentage):
    return bill * percentage / 100


# Function to split the bill
def split_bill(total, people):
    return total / people


# Function to calculate everyone's share
def calculate_share(bill, percentage, people):
    tip = calculate_tip(bill, percentage)
    total = bill + tip
    share = split_bill(total, people)

    return tip, total, share


# Taking input from the user
bill = float(input("Enter total bill: ₹"))
percentage = float(input("Enter tip percentage: "))
people = int(input("Enter number of people: "))


# Validating input
if bill < 0 or percentage < 0 or people <= 0:
    print("Invalid input! Please enter valid values.")

else:
    # Calling the main function
    tip, total, share = calculate_share(
        bill, percentage, people
    )

    # Displaying the results
    print("\n----- BILL BREAKDOWN -----")
    print(f"Original Bill: ₹{bill:.2f}")
    print(f"Tip Amount: ₹{tip:.2f}")
    print(f"Total Bill: ₹{total:.2f}")
    print(f"Number of People: {people}")
    print(f"Each Person Pays: ₹{share:.2f}")
