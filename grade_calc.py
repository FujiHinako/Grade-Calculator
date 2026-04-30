#Function For taking grades for course tuple
def courses_input(courses):
    print("---------------------\n")
    print("MCC Grade Calculation\n")
    print("---------------------\n")
    #iterates the course tuple
    for i in courses:
        #takes int calue grade for each courses
        grade = float(input(f"Enter grade for {i}: "))
        #passes/adds the input to grade list to store
        grades.append(grade) 
#Function for checking grade input errors
def grade_checker(grades):
    if not grades: # Safety check for empty list
        return 0
        
    for is_valid in grades:
        if is_valid < 0 or is_valid > 100:
            print("Invalid Grade!")
            return False
        else:
            return sum(grades) / len(grades)
#Function for evaluating standing using average with a minimum grade 
def evaluate_standing(average,grade):

    lowest = min(grade)
    if average >= 97  and lowest >= 90:
        return "Chairman's Lister"
    elif(average >=94 and lowest>=88):
        return "President's Lister"
    elif(average >=91 and lowest>=85):
        return "Dean's Lister"
    elif(average >=75 ):
        return "Passer"
    else:
        return "Failed"
#Preparing user inputs for final display

#tuple for course names                           
course_names = ('WebDev','GameDev','Python','ADET','Net 1','Rizal','SocSci-102','SocSci-103')

# Grade List where users grade input is stored
grades = []

#passes the value of "course_names" to rake inputs in func "course_input"
courses_input(course_names)

#Passes the grade list values to func "grade_checker"
grade_eval = grade_checker(grades)

#Passes the average grade from grade eval to func "evaluate_standing"
eval_lister_standing = evaluate_standing(grade_eval,grades)

print("-------------------------\n")
print("      Report Card\n")
print("-------------------------\n")
print(f"Average: {grade_eval}")
for i in range(len(course_names)):
    print(f"{course_names[i]}: {grades[i]}")

print("-------------------------\n")
print(f'Your Standing is "{eval_lister_standing}!"')
print("-------------------------\n")







