# %%
print ("(15 marks) Personal income tax in Canada is calculated based on progressive tax rates, which means that different tax rates are applied to different portions of the money a taxpayer makes. Visit the Canada Revenue Agency  website to find out the most current progressive tax rates applicable to Canadian taxpayers. Write a program that will take input from a user for the total annual income then calculate the total income tax that should be paid, ignoring tax credits and deductions that would normally be considered in real tax return.")

# %%
def get_float(prompt): #defines a function getfloat to check if the value entered is a float
    while True:
        try: #check if the input value is a float, if not throw error and ask for input again
            value = float(input(prompt))
            if value >= 0:
                return value
            else:
                print("Please enter a valid number.")
        except ValueError:
            print("Please enter a valid number.")

income = get_float("Enter your total annual income: ")


# %%

B1 = 58523 * 0.14
B2 = (117045 - 58523) * 0.205 #tax bracket amounts to be used, max for each bracket
B3 = (181440 - 117045) * 0.26
B4 = (258482 - 181440) * 0.29


if income <= 58523.00:
    print("Your total Federal income tax is: $", round(income * 0.14, 2))#roundewd to 2 decimal places print the total tax

elif income <= 117045.00:
    print("Your total Federal income tax is: $", round(B1 + (income - 58523.00) * 0.205, 2))

elif income <= 181440.00:
    print("Your total Federal income tax is: $", round(B1 + B2 + (income - 117045.00) * 0.26, 2))

elif income <= 258482.00:
    print("Your total Federal income tax is: $", round(B1 + B2 + B3 + (income - 181440.00) * 0.29, 2))

else:
    print("Your total Federal income tax is: $", round(B1 + B2 + B3 + B4 + (income - 258482.00) * 0.33, 2))


input("Press enter to exit.")
