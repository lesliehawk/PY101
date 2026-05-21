
# Loan_Calculator.rb

# Build a loan calculator (mortgage or car, it's the same thing).
# You'll need three pieces of information:

# 1. the loan amount [x]
# 2. the Annual Percentage Rate (APR) [x]
# 3. the loan duration [x]

def prompt(message):
    print(f"==> {message}")

def invalid_number(number_str):
    try:
        if number_str <= 0:
            raise ValueError(f"Amount must be greater than zero.")
    except ValueError:
        return True

    return False

while True:
    prompt("Welcome to Loan Calculator!")
    prompt("Please enter the loan amount (ex. 100000 = $100,000):")
    loan_amount = int(input())
    while invalid_number(loan_amount):
        prompt("Please enter a positive loan amount.")
        loan_amount = int(input())

    prompt("Please enter the Annual Percentage Rate (APR) (ex. 3.5 for 3.5%):")
    apr = float(input()) / 100

    while invalid_number(apr):
        prompt("Please enter a positive APR.")
        apr = int(input())

    prompt("Please enter the loan duration in months:")
    loan_duration = int(input())

    while invalid_number(loan_duration):
        prompt("Please enter a positive number of months.")
        loan_duration = int(input())

    # From the above, you'll need to calculate the following two things:

    # 1. monthly interest rate (APR / 12)
    monthly_int_rate = apr / 12

    # 2. loan duration in months
    print(loan_duration)

    # You can use the following formula:

    # m = p * (j / (1 - (1 + j)**(-n)))

    # m = monthly payment
    # p = loan amount
    # j = monthly interest rate
    # n = loan duration in months

    monthly_payment = loan_amount * (monthly_int_rate / (1 - ((1 + monthly_int_rate)**(-loan_duration))))
    monthly_payment = "%.2f" % round(monthly_payment, 2)

    prompt(f"${loan_amount} at {round((apr * 100), 2)} interest over {loan_duration} months")
    prompt(f"Your monthly payment is: ${monthly_payment}/month")

    prompt("Would you like to perform another calculation? (y/n)")
    answer = input().lower()
    while True:
        if answer[0] == 'n' or answer[0] == 'y':
            break
        prompt("Please enter 'y' or 'n'.")
        answer = input().lower()

    if answer[0] == 'n':
        prompt("Thank you for using Loan Calculator. Goodbye.")
        break

# When you write your program,
# don't use the single-letter variables m, p, j, and n;
# use explicit names. [x]
# For instance, you may want to use loan_amount instead of p.

# Finally, don't forget to run your code through pylint.

# Hints:

# Decide what input formats your program expects. For example, should the user enter an interest rate of 5% as 5 or .05?
# If you're working with an Annual Percentage Rate (APR), you need to convert it to a monthly interest rate for use in the formula.
# Be careful about the loan duration -- are you working with months or years? Choose variable names carefully to assist in remembering.
# Think about edge cases. There are plenty of edge cases to work with in this problem, and each presents interesting challenges. For instance, consider whether you want to support no-interest loans or loans that might be payable over a period of time that is not an integer number of years (for instance, 2.5 years (30 months)).
# You can use this loan calculator to check your results.