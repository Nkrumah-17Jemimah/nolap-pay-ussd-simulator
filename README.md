NOLAP Pay USSD Simulator
Final Project – Code The Vacation With Mortoti Bootcamp
Author
Name: Nkrumah Jemimah Matamafo
Project Title: NOLAP Pay – Python-Based USSD Simulation System
Overview of the Project
The NOLAP Pay USSD Simulator is a Python-based command-line application designed to simulate a mobile money - USSD - experience with the code *1145#. It provides functionality that will allow a user to create an account, log in securely, and conduct transactions like transfers, buying airtime, depositing, withdrawing funds, and checking balance. Everything is in memory; once the program ends, the data is gone.
Features
1. Account Creation and Login
Register with a 10-digit phone number and 4-digit PIN. Log in with your PIN if you're already a user.
2. Main Menu
Once the customer has logged in, the following USSD menu is displayed:

Welcome to NOLAP Pay!
1. Transfer Money
2. Buy Airtime (Self)
3. Withdraw & Deposit
4. Check Balance
5. Change PIN

0. Exit
3. Transfer Money
Send money to another NOLAP Pay user: Transaction includes confirmation and fees
- 0.75% of the amount.
- A maximum of GHS 15 for transactions over GHS 2,000.
4. Buy Airtime
Buy airtime for self after PIN confirmation.
5. Withdrawal and Deposit
Withdraw: Costs the amount plus a fee of 1% or GHS 20 for GHS 2,000+.
Deposit: adds money to account without a PIN.
6. Check Balance
Requires correct PIN before displaying available balance.
7. Change PIN
Update the user’s 4-digit PIN securely.
8. Quit
Graceful program termination with a thank-you message.
Dynamic Charges
Transaction Typeanio_CATEGORY	Rate	limit	Cap
P2P Transfer	0.75%	GHS 15 (≥ GHS 2000)
Withdrawal	1%	GHS 20 (≥ GHS 2000)
Technical Details
Language: Python 3
Storage: In-memory dictionary (i.e., no external database)
Structure: Organized into functions for clarity
Validate for valid phone number, PIN, and sufficient balance.
Error Handling: Prevents crashes from invalid input
How to Run
1. Clone the repository:
git clone https://github.com/Nkrumah-17Jemimah/nolap-pay.git
2. Change to the project folder:
cd nolap-pay
3. Run the Python script:
python nolap_pay.py
Example In-Memory Database
user_database =
"0200123456": {"pin": "1234", "balance": 150.75}
"0500654321": {"pin": "9988", "balance": 45.00}
This is done by first finding the area under the curve of a normal distribution between the mean and the given value of the variable for which one wants to determine the probability.
License Created as a part of Code The Vacation With Mortoti Bootcamp. For educational purposes only.
