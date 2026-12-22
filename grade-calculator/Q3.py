# %%
print("(10 marks) An employer pays his employees $15/hour for the first 8 hours of a weekday, $21/hour for all other hours as overtime. Write a program that will take two inputs from a user, the first to identify either a workday or weekend, and the second for the hours worked. The program should calculate the amount of the money the employee should be paid for each day.")

# %%
def get_int(prompt): #defines a function getint to check if the value entered is an int
    while True:
        try: #check if the input value is int, if now throw error and ask for input again
            value = int(input(prompt))
            if value == 1 or value == 2:#check if value is 1 or 2
                return value
            else: # if not print message and start again
                print("Please enter 1 or 2")
        except ValueError:
            print("Please enter 1 or 2")


# %%
print("is today a\n (1)Weekday\n (2)Weekend")
day = get_int("Enter 1 or 2: ")

# %%
def get_time(prompt): #defines a function getint to check if the value entered is an int
    while True:
        try: #check if the input value is int, if now throw error and ask for input again
            value = int(input(prompt))
            if value >= 0 and value <= 24:#check if value is between 0 and 24
                return value
            else: # if not print message and start again
                print("Please enter a number less than 24 and greater than 0")
        except ValueError:
            print("Please enter a whole number.")
            
            
hours = get_time("Enter the number of hours worked: ")
if day == 1: #if weekday
    if hours <= 8:
        pay = hours * 15
    else:
        pay = (8 * 15) + ((hours - 8) * 21)
elif day == 2: #if weekend
    pay = hours * 21

print(f"The employee should be paid ${pay:.2f} for the day.")


input("Press enter to exit.")
