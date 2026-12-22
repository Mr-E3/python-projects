# %%
print("(20 marks) In universities and colleges, professors commonly mark students’ assignments and exams to percentage grades. The percentage grade for the course is then calculated from assignment and exam grades using a weighted average formula. Officially, however, letter grades and grade points are more commonly used to measure learners’ performance in courses and programs, as shown on transcripts. For this small project, investigate the grading system in your province and develop a conversion table between percentage grades and the grade point average (GPA), then design and write a program that takes the input of the percentage grade, converts it to GPA, then prints it out.")

# %%
def get_float(prompt): #defines a function getfloat to check if the value entered is a float
    while True:
        try: #check if the input value is a float, if not throw error and ask for input again
            value = float(input(prompt))
            if value >= 0 and value <= 100: #check if value is between 0 and 100
                return value
            else:
                print("Please enter a valid number.");
        except ValueError:
            print("Please enter a valid number.");
grade = get_float("Enter your percentage grade: ");


# %%
if grade >= 90:
    gpa = 4.0;
    letter = "A+";
elif grade >= 85:
    gpa = 4.0;
    letter = "A";
elif grade>= 80:
    gpa = 3.7;
    letter = "A-";
elif grade >= 76: #this can also be written using a switch or match/case
    gpa = 3.3;
    letter ="B+";
elif grade >= 73:
    gpa = 3.0;
    letter = "B";
elif grade >= 70:
    gpa = 2.7;
    letter = "B-";
elif grade >= 67:
    gpa = 2.3;
    letter = "C+";
elif grade >= 64:
    gpa = 2.0;
    letter = "C";
elif grade >= 60:
    gpa = 1.7;
    letter = "C-";
elif grade >= 55:
    gpa = 1.3;
    letter = "D+";
elif grade >= 50:
    gpa = 1.0;
    letter = "D";
else:
    gpa = 0.0;
    letter = "F";

print("Your GPA is: ", gpa,"\nYour letter grade is: ", letter,  "\nYour percentage grade is: ", grade);

input("Press enter to exit.");
