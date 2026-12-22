# %%
print("question 1 (5 marks) Write a program that will read three numbers from the user and then print out the biggest number among the three.")


# %%
print("Give me 3 numbers and I'll tell you which is largest!")

# %%
def get_int(prompt): #defines a function getint to check if the value entered is an int
    while True:
        try: #check if the input value is int, if now throw error and ask for input again
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")

Num1 = get_int("Enter the first number: ")

# %%
Num2 = get_int("Enter the second number: ")

# %%
Num3 = get_int("Enter the third number: ")

# %%
if Num1 == Num2 == Num3:  #first check if all are equal
    print("The numbers are equal")
else:
    largest = max(Num1, Num2, Num3) # if all are not equal check which is max
    print("The largest number is:", largest)

input("Press enter to exit.")
