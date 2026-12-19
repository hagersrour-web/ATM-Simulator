PIN = "1234"
login_successful = False
session_active = True
deposit_valid = False
PIN_valid = False
Account_balance = 1000
Opening_balance = 1000
attempts = 2
init_attempt = 0
Deposit_limit = 10000
Deposit_count = 0
Deposit_total = 0
Withdrawal_count = 0
Withdrawal_total = 0
Withdrawal_limit = 2000
Denominations = [200, 100,50]
Transaction_history = []
User_PIN = input(" Enter your PIN: ")
if User_PIN == PIN:
    login_successful = True
else:
    while init_attempt < attempts and login_successful == False:
        User_PIN= input("please enter your PIN: ")
        if User_PIN != PIN:
             init_attempt += 1
        else:
            login_successful = True
    if login_successful == False:
           print("Access Denied. Maximum attempts reached!")
       
if login_successful == True:
    while session_active == True:
          user_choice = input("""
             
             1. Check Balance
             2. Deposit
             3. Withdraw
             4. Change PIN
             5. Transaction History
             6. Filter Transactions
             7. Session Summary
             8. Exit
             
             Please enter the number of your choice (1-8):  
             """)
          if user_choice == "1":
               print("your current balance is: ", Account_balance, "EGP")
          elif user_choice =="2":
               user_deposit= input("enter your deposit ")
               deposit_valid = True
               for digit in user_deposit:
                    if digit < "0" or digit > "9":
                         deposit_valid = False
               if len(user_deposit) == 0 or len(user_deposit) > 5:
                         deposit_valid = False
               while deposit_valid == False:
                     print("Invalid deposit amount")
                     user_deposit = input("enter your deposit ")
                     deposit_valid = True
                     for digit in user_deposit:
                            if digit < "0" or digit > "9":
                                   deposit_valid = False
                     if len(user_deposit) == 0 or len(user_deposit) > 5:
                                   deposit_valid = False
               user_deposit = int(user_deposit)     
               if user_deposit > 0 and user_deposit <= Deposit_limit:
                    deposit_confirmation = input("Please enter Y to confirm or N to cancel: ").upper()
                    while deposit_confirmation != "Y" and deposit_confirmation != "N":
                           print("Invalid confirmation. Please enter Y or N.")
                           deposit_confirmation = input("Please enter Y to confirm or N to cancel: ").upper()
                    if deposit_confirmation == "Y":
                         Deposit_count+= 1
                         Deposit_total = Deposit_total + user_deposit
                         Account_balance = Account_balance + user_deposit
                         Transaction_history.append(["Deposit", user_deposit, Account_balance])     
                    else:
                         print("deposit is cancelled")
               else:
                      print("Invalid deposit amount.")
          elif user_choice == "3":
                 user_withdrawal = input("enter your withdrawal amount ")
                 withdrawal_valid = True
                 for digit in user_withdrawal:
                        if digit < "0" or digit > "9":
                               withdrawal_valid = False
                 if len(user_withdrawal) == 0 or len(user_withdrawal) > 5:
                        withdrawal_valid = False
                 while withdrawal_valid == False:
                          print("Invalid withdrawal amount")
                          user_withdrawal = input("enter your withdrawal amount ")
                          withdrawal_valid = True
                          for digit in user_withdrawal:
                                  if digit < "0" or digit > "9":
                                         withdrawal_valid = False
                          if len(user_withdrawal) == 0 or len(user_withdrawal) > 5:
                                 withdrawal_valid = False
                 user_withdrawal = int(user_withdrawal)
                 if user_withdrawal > 0 and user_withdrawal % 50 == 0 and user_withdrawal <= Account_balance:
                   if Withdrawal_total + user_withdrawal <= Withdrawal_limit:
                         withdrawal_confirmation = input("Please enter Y to confirm or N to cancel: ").upper()
                         while withdrawal_confirmation != "Y" and withdrawal_confirmation != "N":
                                print("Invalid confirmation. Please enter Y or N.")
                                withdrawal_confirmation = input("Please enter Y to confirm or N to cancel: ").upper()
                         if withdrawal_confirmation == "Y":
                                 Withdrawal_count += 1
                                 Withdrawal_total = Withdrawal_total + user_withdrawal
                                 Account_balance = Account_balance - user_withdrawal
                                 Transaction_history.append(["Withdrawal", user_withdrawal, Account_balance])
                                 cash_breakdown = user_withdrawal
                                 for denomination in Denominations:
                                        notes_count = cash_breakdown // denomination
                                        cash_breakdown = cash_breakdown % denomination
                                        print(denomination, "EGP notes:", notes_count)
                                 print("Current balance:", Account_balance, "EGP")
                                 print("Remaining withdrawal allowance:", Withdrawal_limit - Withdrawal_total, "EGP")
                         else:
                               print("Withdrawal is cancelled")
                   else:
                          print("Withdrawal limit exceeded.")
                 else:
                       print("Invalid withdrawal amount.")
          elif user_choice =="4":
                current_PIN = input("Please enter your current PIN: ")
                if current_PIN == PIN:
                      print("Current PIN is correct.")
                      new_PIN = input("Please enter your new PIN: ")
                      PIN_valid = True
                      for digit in new_PIN:
                            if digit < "0" or digit > "9":
                                     PIN_valid = False
                      if len(new_PIN) != 4:
                              PIN_valid = False
                      while PIN_valid == False:
                              print("Invalid PIN. Please enter exactly 4 digits.")
                              new_PIN = input("Please enter your new PIN: ")
                              PIN_valid = True
                              for digit in new_PIN:
                                   if digit < "0" or digit > "9":
                                      PIN_valid = False
                              if len(new_PIN) != 4:
                                     PIN_valid = False
                      if new_PIN != PIN:
                            confirm_PIN = input("Please re-enter your new PIN: ")
                            if confirm_PIN == new_PIN:
                                  PIN = new_PIN
                                  print("PIN changed successfully.")
                            else:
                                    print("PIN confirmation does not match.")
                      else:
                            print("New PIN must be different from current PIN.")
                else:
                        print("Incorrect PIN.")                                
          elif user_choice =="5":
                if len(Transaction_history) == 0:
                        print("No transactions yet.")
                else:
                      transaction_count= 0
                      for transaction in Transaction_history:
                            transaction_count+=1
                            print (transaction_count , transaction)         
          elif user_choice =="6":
                filter_transaction= input(" Enter 1 for Deposits or 2 for Withdrawals:  ")
                while filter_transaction != "1" and filter_transaction != "2":
                       print("Invalid choice. Please enter 1 or 2.")
                       filter_transaction = input("Enter 1 for Deposits or 2 for Withdrawals: ")
                transaction_filter = 0
                transaction_total = 0
                transaction_number = 0
                if filter_transaction == "1":
                       for transaction in Transaction_history:
                              transaction_number +=1
                              if transaction[0] == "Deposit":
                                   transaction_filter+=1
                                   transaction_total += transaction[1]
                                   print (transaction_number,transaction)
                else: 
                      for transaction in Transaction_history:
                            transaction_number +=1
                            if transaction[0] == "Withdrawal":
                                  transaction_filter+=1
                                  transaction_total += transaction[1]
                                  print(transaction_number,transaction)
                print("Number of transactions:",transaction_filter)
                print("Total amount:", transaction_total, "EGP")
                if transaction_filter == 0:
                      print("No matching transactions found.")
          elif user_choice =="7":
                 summary_deposit_count = 0
                 summary_deposit_total = 0
                 summary_withdrawal_count = 0
                 summary_withdrawal_total = 0
                 largest_deposit = 0
                 largest_withdrawal = 0
                 for transaction in Transaction_history:
                       if transaction[0] == "Deposit":
                              summary_deposit_count += 1
                              summary_deposit_total += transaction[1]
                              if transaction[1] > largest_deposit:
                                    largest_deposit = transaction[1]
                       else: 
                             summary_withdrawal_count += 1
                             summary_withdrawal_total += transaction[1]
                             if transaction[1] > largest_withdrawal:
                                    largest_withdrawal = transaction[1]
               
                
                 print("Opening balance:", Opening_balance, "EGP")
                 print("Current balance:", Account_balance, "EGP")
                 print("Total deposits:", summary_deposit_total, "EGP")
                 print("Deposit count:", summary_deposit_count)
                 if summary_deposit_count > 0:
                        print("Largest successful deposit: ", largest_deposit, "EGP")
                 else:
                         print("No successful deposits yet.")
                 print("Total withdrawals:", summary_withdrawal_total, "EGP")
                 print("Withdrawal count:", summary_withdrawal_count)
                 if summary_withdrawal_count > 0:
                       print("Largest successful withdrawal: ", largest_withdrawal, "EGP")
                 else:
                       print("No successful withdrawals yet.") 
                 print("Remaining withdrawal allowance:", Withdrawal_limit - summary_withdrawal_total, "EGP")
             
          elif user_choice =="8":
                summary_deposit_count = 0
                summary_deposit_total = 0
                summary_withdrawal_count = 0
                summary_withdrawal_total = 0
                largest_deposit = 0
                largest_withdrawal = 0
                for transaction in Transaction_history:
                          if transaction[0] == "Deposit":
                               summary_deposit_count += 1
                               summary_deposit_total += transaction[1]
                               if transaction[1] > largest_deposit:
                                        largest_deposit = transaction[1]
                          else: 
                                    summary_withdrawal_count += 1
                                    summary_withdrawal_total += transaction[1]
                                    if transaction[1] > largest_withdrawal:
                                         largest_withdrawal = transaction[1]
                              
                               
                print("Opening balance:", Opening_balance, "EGP")
                print("Current balance:", Account_balance, "EGP")
                print("Total deposits:", summary_deposit_total, "EGP")
                print("Deposit count:", summary_deposit_count)
                if summary_deposit_count > 0:
                     print("Largest successful deposit: ", largest_deposit, "EGP")
                else:
                     print("No successful deposits yet.")
                print("Total withdrawals:", summary_withdrawal_total, "EGP")
                print("Withdrawal count:", summary_withdrawal_count)
                if summary_withdrawal_count > 0:
                      print("Largest successful withdrawal: ", largest_withdrawal, "EGP")
                else:
                     print("No successful withdrawals yet.") 
                print("Remaining withdrawal allowance:", Withdrawal_limit - summary_withdrawal_total, "EGP")
                print("Thank you for using our ATM. Goodbye!")
                session_active = False
          else:
               print ("invalid choice enter the number of your choice (1-8)")



       