# TRAVELMATE - TRAVEL BUDGET PLANNER
from datetime import date

FILE = "travel.txt"
CATEGORIES = ("Hotel", "Food", "Transport", "Shopping", "Other")


# OOP - CLASS AND OBJECT
class Trip:

    def __init__(self, destination, budget):
        self.destination = destination
        self.budget = budget
        self.expenses = []

    def add_expense(self, category, amount):
        expense = {
            "category": category,
            "amount": amount,
            "date": str(date.today())
        }
        self.expenses.append(expense)

# Functions
def calculate_total(expenses):
    return sum(e["amount"] for e in expenses)


# SAVE ALL TRIPS
def save_data(trips):
    try:
        with open(FILE, "w") as f:

            for trip in trips:

                f.write("TRIP|" + trip.destination + "|")
                f.write(str(trip.budget) + "\n")

                for expense in trip.expenses:
                    f.write("EXPENSE|")
                    f.write(expense["category"] + "|")
                    f.write(str(expense["amount"]) + "|")
                    f.write(expense["date"] + "\n")

                f.write("END\n")

    except OSError:
        print("Unable to save data!")


# LOAD ALL TRIPS
def load_data():
    trips = []

    try:
        with open(FILE, "r") as f:

            trip = None

            for line in f:
                parts = line.strip().split("|")

                if parts[0] == "TRIP":
                    trip = Trip(parts[1], float(parts[2]))

                elif parts[0] == "EXPENSE" and trip is not None:

                    expense = {
                        "category": parts[1],
                        "amount": float(parts[2]),
                        "date": parts[3]
                    }

                    trip.expenses.append(expense)

                elif parts[0] == "END" and trip is not None:
                    trips.append(trip)
                    trip = None

        return trips

    except FileNotFoundError:
        return []

    except (ValueError, IndexError, OSError):
        print("Unable to read saved data!")
        return []


# CREATE NEW TRIP
def create_trip(trips):

    destination = input("Enter your destination: ").strip().title()

    if not destination or "|" in destination:
        print("Invalid destination!")
        return

    try:
        budget = float(input("Enter your total budget: "))

        if budget <= 0:
            print("Budget must be greater than zero!")
            return

        trip = Trip(destination, budget)
        trips.append(trip)

        save_data(trips)

        print("New trip created successfully!")

    except ValueError:
        print("Please enter a valid budget!")


# VIEW ALL TRIPS
def view_trips(trips):

    if len(trips) == 0:
        print("No trips available.")
        return

    print("\n========== ALL TRIPS ==========")

    for i, trip in enumerate(trips, 1):

        total = calculate_total(trip.expenses)

        print("\nTrip ID:", i)
        print("Destination:", trip.destination)
        print("Budget:", f"Rs. {trip.budget:,.2f}")
        print("Total Expenses:", f"Rs. {total:,.2f}")
        print("Remaining:", f"Rs. {trip.budget - total:,.2f}")


# SMART SPENDING ANALYSIS

def smart_analysis(trip):

    if len(trip.expenses) == 0:
        print("No expenses available for analysis.")
        return

    total = calculate_total(trip.expenses)

    print("\n====== SMART SPENDING ANALYSIS ======")

    category_totals = {}

    # CATEGORY-WISE CALCULATION
    for expense in trip.expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount

        else:
            category_totals[category] = amount

    # DISPLAY CATEGORY-WISE PERCENTAGE
    print("\nCategory-wise Spending:")

    for category, amount in category_totals.items():

        percentage = (amount / total) * 100

        print(category, ": Rs.", f"{amount:,.2f}",
              "-", f"{percentage:.2f}%")

    # HIGHEST SPENDING CATEGORY
    highest = max(category_totals, key=category_totals.get)
    highest_percentage = (category_totals[highest] / total) * 100

    print("\nHighest Spending Category:", highest)

    # SMART SUGGESTIONS
    print("\nSmart Suggestions:")

    if highest_percentage >= 50:
        print("Try reducing your", highest, "expenses.")

    else:
        print("Continue monitoring your spending habits.")

    budget_used = (total / trip.budget) * 100

    if budget_used > 100:
        print("You have exceeded your total budget!")

    elif budget_used >= 80:
        print("Warning! You have used most of your budget.")

    else:
        print("Your spending is within a healthy budget range.")



# MANAGE SELECTED TRIP
def manage_trip(trip, trips):

    while True:

        print("\n======", trip.destination.upper(), "======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Check Remaining Budget")
        print("5. View Trip Summary")
        print("6. Smart Spending Analysis")
        print("7. Back to Main Menu")
        
        choice = input("Enter your choice: ").strip()

        # ADD EXPENSE
        if choice == "1":

            print("\nAvailable Categories:")

            for i, cat in enumerate(CATEGORIES, 1):
                print(i, cat)

            try:
                n = int(input("Choose category number: "))

                if n not in range(1, len(CATEGORIES) + 1):
                    print("Invalid category!")
                    continue

                category = CATEGORIES[n - 1]
                amount = float(input("Enter expense amount: "))

                if amount <= 0:
                    print("Enter a valid amount!")

                else:
                    trip.add_expense(category, amount)
                    save_data(trips)
                    print("Expense added successfully!")

            except ValueError:
                print("Please enter valid input!")

        # VIEW EXPENSES
        elif choice == "2":

            if len(trip.expenses) == 0:
                print("No expenses recorded.")

            else:
                print("\nYour Expenses:")

                for expense in trip.expenses:
                    print(
                        expense["category"],
                        "- Rs.",
                        f'{expense["amount"]:,.2f}',
                        "-",
                        expense["date"]
                    )

        # TOTAL EXPENSES
        elif choice == "3":

            total = calculate_total(trip.expenses)
            print("Total Expenses: Rs.", f"{total:,.2f}")

        # REMAINING BUDGET
        elif choice == "4":

            total = calculate_total(trip.expenses)
            remaining = trip.budget - total

            print("Total Budget:", f"{trip.budget:,.2f}")
            print("Total Spent:", f"{total:,.2f}")
            print("Remaining Budget:", f"{remaining:,.2f}")

            if remaining < 0:
                print("Warning! Budget exceeded!")

            elif remaining <= trip.budget * 0.2:
                print("Warning! Only 20% budget remaining!")

            else:
                print("You are within your budget.")

        # TRIP SUMMARY
        elif choice == "5":

            total = calculate_total(trip.expenses)

            print("\n======= TRIP SUMMARY =======")
            print("Destination:", trip.destination.upper())
            print("Trip ID:", trips.index(trip) + 1)
            print("Total Budget:", f"{trip.budget:,.2f}")
            print("Total Expenses:", f"{total:,.2f}")
            print("Remaining Budget:",
                  f"{trip.budget - total:,.2f}")
            print("Number of Expenses:", len(trip.expenses))

            # SET - UNIQUE CATEGORIES
            used = {e["category"] for e in trip.expenses}
            print("Categories Used:", used)

            # CATEGORY-WISE TOTAL
            for cat in used:

                total_cat = sum(
                    e["amount"] for e in trip.expenses
                    if e["category"] == cat
                )

                print(cat, ":", f"Rs. {total_cat:,.2f}")
        # SMART SPENDING ANALYSIs
        elif choice == "6":
            smart_analysis(trip)
            
        # BACK TO MAIN MENU
        elif choice == "7":
            break

# MAIN PROGRAM

trips = load_data()

if len(trips) > 0:
    print("Previous trips loaded successfully!")

while True:

    print("\n========== TRAVELMATE ==========")
    print("1. Create New Trip")
    print("2. View All Trips")
    print("3. Manage Existing Trip")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    # CREATE TRIP
    if choice == "1":

        create_trip(trips)
    # VIEW ALL TRIPS
    elif choice == "2":

        view_trips(trips)
    # MANAGE EXISTING TRIP
    elif choice == "3":
        if len(trips) == 0:
            print("No trips available. Create a trip first!")

        else:
            view_trips(trips)

            try:
                n = int(input("\nEnter Trip ID to manage: "))

                if n in range(1, len(trips) + 1):
                    manage_trip(trips[n - 1], trips)

                else:
                    print("Invalid Trip ID!")

            except ValueError:
                print("Please enter a valid number!")

    # EXIT
    elif choice == "4":

        save_data(trips)
        print("Thank you for using TravelMate!")
        break

    else:
        print("Invalid choice! Please try again.")
