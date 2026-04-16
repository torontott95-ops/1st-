def Atm_Cash(): 
    """
    Ask user for a cash amount and break it down into bills and coins
    """

    while True:
        try:
            # Ask user for a money amount; entering 0 exits the function
            x = float(input('Welcome! Enter a cash amount and this program will show you how many $100, $50, $20, $10, $5, $1 bills and coins make up that amount: '))
            if x == 0:  
                break
        except ValueError:
            # Handles input that is not a number
            print("Please enter a valid number!")
            continue

        cash = "Your Cash is: "

        # Breaks total into $100 bills
        if (x // 100) > 0:
            cash += str(int(x // 100)) + " - $100 "
            x -= (x // 100) * 100

        # Breaks into $50 bills
        if (x // 50) > 0:
            cash += str(int(x // 50)) + " - $50 "
            x -= (x // 50) * 50

        # Breaks into $20 bills
        if (x // 20) > 0:
            cash += str(int(x // 20)) + " - $20 "
            x -= (x // 20) * 20

        # Breaks into $10 bills
        if (x // 10) > 0:
            cash += str(int(x // 10)) + " - $10 "
            x -= (x // 10) * 10

        # Breaks into $5 bills
        if (x // 5) > 0:
            cash += str(int(x // 5)) + " - $5 "
            x -= (x // 5) * 5

        # Breaks into $1 bills
        if (x // 1) > 0:
            cash += str(int(x // 1)) + " - $1 "
            x -= (x // 1) * 1

        # Rounds leftover to avoid floating point issues
        x = round(x, 2)

        # Breaks into quarters
        if (x // 0.25) > 0:
            cash += str(int(x // 0.25)) + " - $0.25 "
            x -= (x // 0.25) * 0.25
            x = round(x, 2)

        # Breaks into dimes
        if (x // 0.10) > 0:
            cash += str(int(x // 0.10)) + " - $0.10 "
            x -= (x // 0.10) * 0.10
            x = round(x, 2)

        # Breaks into nickels
        if (x // 0.05) > 0:
            cash += str(int(x // 0.05)) + " - $0.05 "
            x -= (x // 0.05) * 0.05
            x = round(x, 2)

        # Breaks into pennies
        if (x // 0.01) > 0:
            cash += str(int(x // 0.01)) + " - $0.01 "
            x -= (x // 0.01) * 0.01

        print(cash)

        # Ask to repeat or exit
        again = input("\nWould you like another transaction? Yes or No: ").strip().lower()
        if again != "yes":
            break




def MultiplicationTable():
    """
    Displays multiplication tables from 1 to 5 repeatedly until user chooses to exit
    """
    while True:
        # Shows a full 1-5 multiplication grid
        print("\nHere are your Multiplication Tables 1-5:\n")
        for m in range(1, 6):
            for n in range(1, 6):
                print(f"{m} x {n} = {m * n}", end="\t")
            print()  # Moves to next row

        # Ask if user wants to see tables again
        again = input("\nWould you like to see the multiplication table again? (Yes/No): ").strip().lower()
        if again != "yes":
            break




def GeorgeHarrison():
    # Repeats until user chooses not to continue
    while True:
        # Asks for a number representing days after his birthday
        day = int(input("The late George Harrison was an English musician and the lead guitarist for the Beatles. His birthday is February 25. *Enter a number from 1-40* to see how many  days have passed since his birthday: "))

        # Input validation
        if day < 1 or day > 40:
            print("Invalid number! Must be 1-40.")
            continue

        date_output = "The date is "

        # Converts day count into a real calendar date
        if day <= 3:
            date = 25 + day
            month = "February"
        elif day <= 34:
            date = day - 3
            month = "March"
        else:
            date = day - 34
            month = "April"

        print(date_output + month + " " + str(date) + ", 2025.")

        # Ask if user wants to repeat
        again = input("\nWould you like to find another date? Yes or No: ").strip().lower()
        if again != "yes":
            break
 


# US Facts Menu
def ListMenu():
    """
    Displays facts about the United States.
    Repeats until the user chooses to exit.
    """

    # Intro message shown immediately when option 4 is selected
    print("\nWant to discover some US facts? Click a number from 1-5")
    
    while True:
        # Menu options displayed every loop
        print("1. Capital")
        print("2. National Bird")
        print("3. National Flower")
        print("4. First US President")
        print("5. National Tree")
        print("0. Quit\n")

        # Ensures user enters a number
        try:
            num = int(input("Make a selection from the menu: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        # Each number prints a different US fact
        if num == 1:
            print("Washington, DC is the capital of the United States.")
        elif num == 2:
            print("The American Bald Eagle is the national bird.")
        elif num == 3:
            print("The Rose is the national flower.")
        elif num == 4:
            print("George Washington was the first President of the United States.")
        elif num == 5:
            print("The Oak tree is the national tree of the United States.")
        elif num == 0:
            # Exits back to main menu
            print("Exiting PythonMenu.\n")
            break
        else:
            print("Invalid selection. Try again.")

        # Repeat menu or exit
        again = input("\nWould you like to another go? Yes or No: ").strip().lower()
        if again != "yes":
            break


import turtle  # Required for TurtleStar graphics

def TurtleStar():
    print("\nYour turtle graphic will now appear. After it finishes, you will have the option to draw another one or return to the main menu.\n")

    while True:  # loop so user can choose to draw again
        # Draws the spinning star shape
        t = turtle.Turtle()
        t.hideturtle()
        t.color("blue", "light blue")
        t.begin_fill()
        for i in range(36):
            t.forward(200)
            t.left(170)
        t.end_fill()

        # Ask user if they want another star
        again = input("\nWould you like to draw another turtle star? Yes or No: ").strip().lower()

        # Clear the screen before drawing again
        turtle.clearscreen()

        if again != "yes":
            break  # return to main menu




def timeconverter():
    # Introduction message
    print("Welcome! This tool converts any positive number into hours and minutes.")

    while True:
        # Ask for minutes to convert
        minutes = int(input("\nEnter the number of minutes you want to convert: "))

        # Convert into hours + leftover minutes
        hours = minutes // 60
        remaining_minutes = minutes % 60

        # Show result
        print(f"{minutes} minutes is equal to {hours} hour(s) and {remaining_minutes} minute(s).")

        # Ask if user wants to repeat
        again = input("\nWould you like to try another amount of minutes? Yes or No: ").strip().lower()
        if again != "yes":
            break




def AgeConversion():
    # Allows repeating multiple age conversions
    while True:
        # Input age in years
        age = int(input("*Enter your age in years*, and the program will calculate how many months, days, hours, and seconds you have been alive: "))
        
        # Convert age into multiple units
        months = age * 12
        days = age * 365  # Using 365 for simplicity
        hours = days * 24
        seconds = hours * 60 * 60

        # Display results
        print(f"Months: {months}")
        print(f"Days: {days}")
        print(f"Hours: {hours}")
        print(f"Seconds: {seconds}")

        # Ask if user wants to repeat
        again = input("\nWould you like to try another age? Yes or No: ").strip().lower()
        if again != "yes":
            break



def Temp_converter():
    """
    Converts Fahrenheit to Celsius repeatedly until the user chooses to exit.
    """
    print("Welcome! Enter a temperature in Fahrenheit to see its equivalent in Celsius.")

    while True:
        try:
            # Ask user for a temperature in Fahrenheit
            fahrenheit = float(input("\nEnter temperature in Fahrenheit: "))
        except ValueError:
            # Handles non-numeric input
            print("Please enter a valid number!")
            continue

        # Fahrenheit → Celsius formula
        celsius = (fahrenheit - 32) * 5 / 9

        # Show formatted output
        print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")

        # Ask if user wants another conversion
        again = input("\nWould you like to convert another temperature? Yes or No: ").strip().lower()
        if again != "yes":
            break




# Main Menu — controls access to all programs
while True:
    print("\nMain Menu: Choose a project")
    print("1. ATM Cash")
    print("2. Multiplication Table")
    print("3. George Harrison Birthday")
    print("4. US Facts Menu")
    print("5. Turtle")
    print("6. Timeconverter")
    print("7. AgeConversion")
    print("8. Temp_converter")  
    print("0. Exit")

    # User selects a program
    choice = input("Enter your choice: ")

    # Launch the chosen function
    if choice == "1":
        Atm_Cash()
    elif choice == "2":
        MultiplicationTable()
    elif choice == "3":
        GeorgeHarrison()
    elif choice == "4":
        ListMenu()
    elif choice == "5":
        TurtleStar()
    elif choice == "6":
        timeconverter()
    elif choice == "7":
        AgeConversion()
    elif choice == "8":
        Temp_converter()  
    elif choice == "0":
        # Ends the entire application
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid selection. Try again.")
