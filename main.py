#Leenasri M
#7376262AD247
#P31 – Insurance Policy Management System

LIFE_RATE = 0.02
HEALTH_RATE = 0.017

customers = []
policies = []
payments = []
claims = []

class InsurancePolicy:
    def __init__(self,coverage):
        self.coverage = coverage
class LifeInsurance(InsurancePolicy):
    def __init__(self, coverage):
        super().__init__(coverage)
    def premium(self):
         premium = round(self.coverage * LIFE_RATE)
         return premium
class HealthInsurance(InsurancePolicy):
    def __init__(self, coverage):
        super().__init__(coverage)
    def premium(self):
         health_premium = round(self.coverage * HEALTH_RATE)
         return health_premium
    
#Customer registration
def register_customer():
    customer_id = input("Enter the Customer ID: ")
    name = input("Enter the name: ")
    dob = input("Enter the DOB: ")
    mobile = input("Enter the mobile number: ")

    if customer_id == "" or name == "" or dob == "" or mobile == "":
        print("All fields are required!")
        return

    date_parts = dob.split("-")

    if len(date_parts) != 3:
        print("Invalid DOB format! Use DD-MM-YYYY")
        return

    day = date_parts[0]
    month = date_parts[1]
    year = date_parts[2]

    if not day.isdigit() or not month.isdigit() or not year.isdigit():
        print("DOB must contain only numbers and hyphens!")
        return

    day = int(day)
    month = int(month)
    year = int(year)

    if month < 1 or month > 12:
        print("Invalid month!")
        return

    if day < 1 or day > 31:
        print("Invalid day!")
        return

    if year < 1900 or year > 2026:
        print("Invalid year!")
        return

    if month == 2:
            if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                max_days = 29
            else:
                max_days = 28
    elif month == 4 or month == 6 or month == 9 or month == 11:
            max_days = 30
    else:
            max_days = 31
    
    if day < 1 or day > max_days:
            print("Invalid date!")
            return
    
    if len(mobile) != 10 or not mobile.isdigit():
        print("Mobile number must contain exactly 10 digits!")
        return
    
    if "|" in customer_id or "|" in name or "|" in dob or "|" in mobile:
        print("The | symbol is not allowed!")
        return
    
    found = False
    for customer in customers:
        if customer[0] == customer_id:
            found = True

    if found:
        print("Customer ID already exists!")
        return   
    
    customers.append([customer_id, name, dob, mobile])

    print("Customer registered successfully")

    file = open("customers.txt", "a")
    file.write(customer_id + "|" + name + "|" + dob + "|" + mobile + "\n")
    file.close()

#Policy creation

def create_policy():
    policy_id = input("Enter the Policy ID: ")
    customer_id = input("Enter the Customer ID: ")
    insurance_type = input("Enter the type of insurance: ")

    if policy_id == "" or customer_id == "" or insurance_type == "":
        print("All fields are required!")
        return

    if "|" in policy_id or "|" in customer_id or "|" in insurance_type:
        print("The | symbol is not allowed!")
        return

    found_id = False

    for policy in policies:
        if policy[0] == policy_id:
            found_id = True

    if found_id:
        print("Policy ID already exists!")
        return

    insurance_type = insurance_type.upper()

    if insurance_type != "LIFE" and insurance_type != "HEALTH":
        print("Invalid insurance type!")
        return

    found = False

    for customer in customers:
        if customer[0] == customer_id:
            found = True

    if found == False:
        print("Customer not found! Please register first")
        return

    try:
        coverage = int(input("Enter the coverage amount: "))
        term = int(input("Enter the policy duration: "))
    except ValueError:
        print("Please enter valid numbers!")
        return

    if coverage <= 0 or term <= 0:
        print("Coverage and policy term must be greater than zero!")
        return

    if insurance_type == "LIFE":
        policy = LifeInsurance(coverage)
        premium = policy.premium()

    elif insurance_type == "HEALTH":
        policy = HealthInsurance(coverage)
        premium = policy.premium()

    policies.append([policy_id, customer_id, insurance_type, coverage, term, premium, "ACTIVE"])

    file = open("policies.txt", "a")
    file.write(policy_id + "|" + customer_id + "|" + insurance_type + "|" + str(coverage) + "|" + str(term) + "|" + str(premium) + "|ACTIVE\n")
    file.close()

    print("Policy created successfully!")
    print("Premium:", premium)

#Premium Payment Management
def record_payment():
    payment_id = input("Enter the Payment ID: ")
    policy_id = input("Enter the Policy ID: ")
    date = input("Enter the payment date: ")
    amount = input("Enter the payment amount: ")
    paid_amount = 0

    if payment_id == "" or policy_id == "" or date == "" or amount == "":
        print("All fields are required!")
        return

    date_parts = date.split("-")

    if len(date_parts) != 3:
        print("Invalid date format! Use DD-MM-YYYY")
        return

    day=date_parts[0]
    month=date_parts[1]
    year=date_parts[2]

    if not day.isdigit() or not month.isdigit() or not year.isdigit():
            print("Date must contain only numbers and hyphens!")
            return

    day = int(day)
    month = int(month)
    year = int(year)

    if month < 1 or month > 12:
            print("Invalid month!")
            return
    
    if year < 1900 or year > 2026:
            print("Invalid year!")
            return
    
    if month == 2:
                if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
                    max_days = 29
                else:
                    max_days = 28
    elif month == 4 or month == 6 or month == 9 or month == 11:
                max_days = 30
    else:
                max_days = 31
        
    if day < 1 or day > max_days:
                print("Invalid date!")
                return
    
    try:
       amount = float(amount)
    except ValueError:
      print("Please enter a valid amount!")
      return

    if "|" in payment_id or "|" in policy_id or "|" in date:
       print("The | symbol is not allowed!")
       return

    for payment in payments:
            if payment[0] == payment_id:
                print("Payment ID already exists!")
                return

    if amount <= 0:
        print("Payment amount must be greater than zero!")
        return
    
    for payment in payments:
      if payment[1] == policy_id and payment[4] == "PAID":
        paid_amount = paid_amount + payment[3]
    found = False
    for policy in policies:
        if policy[0] == policy_id:
            found = True
            premium = policy[5]
            outstanding = premium - paid_amount
            if outstanding <= 0:
                print("This policy has already been fully paid!")
                return
            
            if amount == outstanding:
                status = "PAID"
                payments.append([payment_id, policy_id, date, amount, status])
                file = open("payments.txt", "a")
                file.write(payment_id + "|" + policy_id + "|" + date + "|" + str(amount) + "|" + status + "\n")
                file.close()
                print("Payment recorded successfully")
            else:
                print("Payment amount does not match the outstanding premium")
    if found == False:
        print("Policy not found")

#Insurance Claim Registration
def register_claim():
    claim_id = input("Enter the Claim ID: ")
    policy_id = input("Enter the Policy ID: ")
    date = input("Enter the date: ")
    reason = input("Enter the reason: ")
    requested_amount = input("Enter the requested amount: ")

    if claim_id == "" or policy_id == "" or date == "" or reason == "" or requested_amount == "":
        print("All fields are required!")
        return

    if "|" in claim_id or "|" in policy_id or "|" in date or "|" in reason or "|" in requested_amount:
            print("The | symbol is not allowed!")
            return

    for claim in claims:
                if claim[0] == claim_id:
                    print("Claim ID already exists!")
                    return
                
    date_parts = date.split("-")
    
    if len(date_parts) != 3:
        print("Invalid date format! Use DD-MM-YYYY")
        return
    
    day=date_parts[0]
    month=date_parts[1]
    year=date_parts[2]
    
    if not day.isdigit() or not month.isdigit() or not year.isdigit():
        print("Date must contain only numbers and hyphens!")
        return
    
    day = int(day)
    month = int(month)
    year = int(year)
    
    if month < 1 or month > 12:
        print("Invalid month!")
        return
        
    if year < 1900 or year > 2026:
        print("Invalid year!")
        return
        
    if month == 2:
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            max_days = 29
        else:
            max_days = 28
    elif month == 4 or month == 6 or month == 9 or month == 11:
        max_days = 30
    else:
        max_days = 31
            
    if day < 1 or day > max_days:
        print("Invalid date!")
        return
   
    try:
        requested_amount = float(requested_amount)
    except ValueError:
        print("Please enter valid claim amount!")
        return

    if requested_amount <= 0:
        print("Claim amount must be greater than zero!")
        return
    
    found = False
    for policy in policies:
        if policy[0] == policy_id:
            found = True
            if policy[6] == 'ACTIVE':
                if requested_amount <= policy[3]:
                    status = "PENDING"
                    claims.append([claim_id, policy_id, date, reason, requested_amount, status])
                    file = open("claims.txt", "a")
                    file.write(claim_id + "|" + policy_id + "|" + date + "|" + reason + "|" + str(requested_amount) + "|" + status + "\n")
                    file.close()
                    print("Claim registered successfully")
                else:
                    print("Claim amount exceeds policy coverage")
            else:
                print("Policy is not active")
    if found == False:
        print("Policy not found")

#Search Customer Policies
def search_customer_policies():
    customer_id = input("Enter the Customer ID: ")
    found = False
    for policy in policies:
        if policy[1] == customer_id:
            found = True
            print(policy[0], policy[2], policy[3], policy[4], policy[5], policy[6])
    if found == False:
        print("No policies found for this customer")

#Display Payment History
def display_payment_history():
    policy_id = input("Enter the Policy ID: ")
    found = False
    for payment in payments:
        if payment[1] == policy_id:
            found = True
            print(payment[0], payment[1], payment[2], payment[3], payment[4])
    if found == False:
        print("No payment records found for this policy")

#Display Claim Status
def display_claim_status():
    claim_id = input("Enter the Claim ID: ")
    found = False
    for claim in claims:
        if claim[0] == claim_id:
            found = True
            print(claim[0], claim[1], claim[2], claim[3], claim[4], claim[5])
    if found == False:
        print("No claim found with this Claim ID")

#Calculate Total Premiums Collected
def total_premiums_collected():
    total=0
    for payment in payments:
        if payment[4] == "PAID":
            total = total + payment[3]
    print("Total premiums collected:", total)

#File Handling 
def load_customers():
    try:
       file = open("customers.txt", "r")
       for line in file:
        if line.strip() == "":
         continue
        data = line.strip().split("|")
        customers.append(data)
       file.close()
    except FileNotFoundError:
      print("Customer file not found")

def load_policies():
    try:
        file = open("policies.txt", "r")
        for line in file:
            if line.strip() == "":
             continue
            data = line.strip().split("|")
            coverage = int(data[3])
            term = int(data[4])
            premium = float(data[5])
            data[3] = coverage
            data[4] = term
            data[5] = premium
            policies.append(data)
        file.close()
    except FileNotFoundError:
        print("Policy file not found")
    
def load_payments():
    try:
        file = open("payments.txt", "r")
        for line in file:
            if line.strip() == "":
                continue
            data = line.strip().split("|")
            amount = float(data[3])
            data[3] = amount
            payments.append(data)
        file.close()
    except FileNotFoundError:
        print("Payment file not found")
    

def load_claims():
    try:
        file = open("claims.txt", "r")
        for line in file:
            if line.strip() == "":
             continue
            data = line.strip().split("|")
            requested_amount = float(data[4])
            data[4] = requested_amount
            claims.append(data)
        file.close()
    except FileNotFoundError:
        print("Claim file not found")

load_customers()
load_policies()
load_payments()
load_claims()

#Main Menu
def main():
    while True:
     print("===== INSURANCE POLICY MANAGEMENT SYSTEM =====")
     print("1. Register Customer")
     print("2. Create Policy")
     print("3. Record Payment")
     print("4. Register Claim")
     print("5. Search Customer Policies")
     print("6. Display Payment History")
     print("7. Display Claim Status")
     print("8. Total Premiums Collected")
     print("9. Exit")

     choice = input("Enter your choice: ")
     print("You selected:", choice)

     if choice == "1":
        register_customer()
     elif choice == "2":
        create_policy()
     elif choice == "3":
        record_payment()
     elif choice == "4":
        register_claim()
     elif choice == "5":
        search_customer_policies()
     elif choice == "6":
        display_payment_history()
     elif choice == "7":
        display_claim_status()
     elif choice == "8":
        total_premiums_collected()
     elif choice == "9":
        print("Thank you for using the Insurance Policy Management System!")
        break
     else:
        print("Invalid choice! Please enter a number between 1 and 9.")
            
main()




    














    







                
                
            
            
               





        





