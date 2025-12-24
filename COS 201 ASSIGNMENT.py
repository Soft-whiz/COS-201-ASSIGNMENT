'''
NAME: OWO David Chukwuebuka
MATRIC NUMBER: BU24SEN1043
DEPARTMENT: Software Engineering
DATE: Tuesday 23RD December, 2025.
'''
# Task: You've been calculate the federal income task based on the populations filing status and taxable income
print("\tINCOME TAX CALCULATOR\n")
print("Kindly Enter your filing status based on the key below:\n")
print("0 --> Single\n1 --> Married Filing Jointly or Qualifying Widow(er)\n2 --> Married Filing Seperately\n3 --> Head Of Household") #Assignment of keys
filing_status = int(input("\nWhat is your filing status (0-3)?\t"))

income = float(input("\nInput your taxable income...\t"))
rates = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]

if filing_status == 0:
    income_range = [8350, 33950, 82250, 171550, 372950]
    #rates = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]
    
elif filing_status == 1:
    income_range = [16700, 67900, 137050, 208850, 372950]
   # rates = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]

elif filing_status == 2:
    income_range = [8350, 33950, 68525, 104425, 186475]
    rates = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]
    
elif filing_status == 3:
    income_range = [11950, 45500, 117450, 190200, 372950]
    #rates = [0.10, 0.15, 0.20, 0.25, 0.30, 0.35]

else:
    print("Kindly Input One Of The Numbers Above")
    exit()
# Calculating the tax...
tax = 0
initial_income_range = 0

for i in range(len(income_range)):
    if income > income_range[i]:
        tax += (income_range[i] - initial_income_range) * rates[i]
        initial_income_range = income_range[i]
    else:
        tax += (income - initial_income_range) * rates[i]
        break
else:
    # If income is above the last bracket
    tax += (income - initial_income_range) * rates[-1]

# Print the result
print(f"\nYour Personal Income Tax is: {tax}")

print("\nThank you for using the tax calculator!")    