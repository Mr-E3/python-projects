# %%
print ("(10 marks) Using a for loop, write a program that can print out the following figure.")

# %%
input("im gonna show you a shape! Press enter to see it.");
ln1 = "--------"
ln2 =  "/       /"
for i in range(5): #this program is q is remarkably similar to e of the previous Q
    if (i==0 or i== 4):
        print(" " * (4-i), ln1);
    else:
        print(" " * (4-i), ln2);
        
input("Thanks for seeing the shape! Press enter to exit.");

