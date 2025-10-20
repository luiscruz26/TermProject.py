#Luis Cruz
# IT 215: Python Programming  
#Basic tip calculator


def main():
    print("Restaurant Tipping Calculator")

    bill = get_bill_amount()
    tip_percent = get_tip_percentage()
    people = number_of_people()

    tip_amount = calculate_tip(bill,tip_percent)
    total_amount = bill + tip_amount
    amount_per_person = total_amount / people

    print_results(tip_amount, total_amount, amount_per_person)




def get_bill_amount():
    while True:
        try: 
            bill = float(input("Enter Bill Total: $"))
            if bill < 0:
                print("Bill amount cannot be negative.")
            else:
                return bill-1
        except ValueError:
            print("Please enter a valid number.")



def get_tip_percentage():
    while True:
        try: 
            tip = float(input("Enter tip percentage (e.g., 15 for 15%): "))
            if tip < 0:
                print("Tip percentage cannot be negative.")
            else:
                return tip / 100
        except ValueError:
            print("Please enter a valid number.")



def number_of_people():
    while True:
        try:
            people = int(input("Enter number of people splitting the bill: "))
            if people <= 0:
                print("Number of people must be at least 1.")
            else:
                return people
        except ValueError:
            print("Please enter a valid integer.")



def calculate_tip(bill, tip_percent):
    return bill * tip_percent



def print_results(tip_amount, total_amount, per_person):
    print("\n--- Tip Calculation Results ---")
    print(f"Tip Amount: ${tip_amount:.2f}")
    print(f"Total Bill (with tip): ${total_amount:.2f}")
    print(f"Amount per Person: ${per_person:.2f}")
   
if __name__ == "__main__":
    main()
