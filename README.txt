INSURANCE POLICY MANAGEMENT SYSTEM

1. Project Overview

The Insurance Policy Management System is a Python-based terminal application used to manage customers, insurance policies, premium payments and insurance claims.

The system allows users to register customers, create insurance policies, record payments, register claims and view customer and payment details.

2. Technologies Used

- Programming Language: Python 3
- Concepts: Classes, Objects, Inheritance, Functions, Lists, Loops and Exception Handling
- File Handling: Text files (.txt)
- Data Storage: Pipe-separated records

3. Features

  1. Register Customer
  2. Create Insurance Policy
  3. Record Premium Payment
  4. Register Insurance Claim
  5. Search Customer Policies
  6. Display Payment History
  7. Display Claim Status
  8. Calculate Total Premiums Collected
  9. Exit the Program

4. Insurance Types

The system supports two types of insurance:

Life Insurance
- Premium Rate: 2% of Coverage Amount

Health Insurance
- Premium Rate: 1.7% of Coverage Amount

5. File Structure

The project uses four text files to store information.

- customers.txt – Stores customer details.
- policies.txt – Stores insurance policy details.
- payments.txt – Stores premium payment details.
- claims.txt – Stores insurance claim details.

Each record is stored on a separate line, and fields are separated using the | symbol.

6. Python Concepts Used

- Classes and Objects
- Inheritance
- Constructors
- Method Overriding
- Functions
- Lists
- Conditional Statements
- Loops
- File Handling
- Exception Handling
- Input Validation
- String Methods

7. Input Validation

The system includes validation for:
- Empty input fields
- Duplicate customer, policy, payment and claim IDs
- Invalid dates
- Invalid numeric values
- Negative and zero amounts
- Invalid insurance types
- Non-existing customers and policies
- Inactive policies
- Claim amounts exceeding policy coverage
- Invalid menu choices

8. How to Run the Project

  1. Install Python 3.
  2. Open the project folder in VS Code or Terminal.
  3. Open the terminal in the project directory.
  4. Execute the following command:
     python main.py
  5. Select the required option from the menu.
  6. Follow the instructions displayed on the terminal.

9. Project Files

- main.py
- customers.txt
- policies.txt
- payments.txt
- claims.txt
- README.txt
- sample_run.txt

10. Conclusion

The Insurance Policy Management System demonstrates the use of fundamental Python programming concepts to develop a menu-driven application. It provides basic insurance management operations and uses text-file handling to maintain records even after the program is closed.