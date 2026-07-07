#function_1 : calculating the salary bouns

def calculate_bouns(base_salary, performance_rating) :
    
    if performance_rating == 5 :
        bouns_percentage = base_salary * 0.20
        print ("Excellent performance! you have a 20% bonus ")
        
    elif performance_rating == 3 or performance_rating == 4 :
        bouns_percentage = base_salary * 0.10
        print("Good performance! you have a 10 % bonus ")
        
    else :
        bouns_percentage = 0
        print("you need more improvement, you have no bonus")
        
    return bouns_percentage
     

# calculating tax

def calculate_tax (gross_salary) :
    
    if gross_salary > 7000 :
        tax_percentage = gross_salary * 0.15
        
    elif 3000 <= gross_salary >= 7000 :
         tax_percentage = gross_salary * 0.10
         
    else:
         tax_percentage = 0
         
    return  tax_percentage    

# core runtime application 

def main_hr_app() :
    print("- - - Corporate Payroll System - - -")
    
# user inputs

emp_name = input("Enter Employee Name : \n ")
base_salary = int(input(" Enter base salary (EGP) : \n"))
rate = int(input(" Enter your performance rating (1-5) : \n"))

# input validation 

if rate > 5 or rate < 1 or base_salary <= 0 :
    print(" ×Invalid data entered. Please restart and check your inputs. ")
    exit()

    
# process flow via functions 

bonus = calculate_bouns( base_salary, rate)
gross_salary = base_salary + bonus
tax= calculate_tax(gross_salary)
net_salary = gross_salary - tax

# outcome statement generator 

print("^" * 40)

print(f" -> payroll statment for : {emp_name.title()}")

print("-" * 40)

print(f"• Base Salary Is : {base_salary : .2f} EGP ")
print(f"• Earned Bonus : {bonus: .2f} EGP ")
print(f"• Tax Deduction : {tax : .2f} EGP ")

print("-" * 40)

print(f" => Net Payable Cash  => {net_salary : .2f} EGP")

print("^" * 40)

main_hr_app()