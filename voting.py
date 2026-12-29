#Voting App Project 
import csv

print('Welcome to the Voting App!')
while True:
    try:
        user_age = int(input('Please enter your age: '))
        break  # Exits the loop if the number is valid
    except ValueError:
        print('Please enter a numeric age to continue.\n')
        
if user_age < 18:
    print('Sorry, you do not qualify to vote at this time, check back later!')
elif user_age >= 18:
    while True:
        try:
            user_name = input('Please enter your full name: ')
            # Check if ANY character in the name is a number or namespace was left blank
            if any(char.isdigit() for char in user_name) or not user_name.strip():
                raise ValueError("Names cannot contain numbers nor can it be blank!") # This forces the program into the except block
            break #exits the loop if the name is all characters and contains no numbers
        except ValueError as error_message:
            print(f"Error: {error_message}") 

    while True:
        user_id =input('Please enter your ID Number: ')
        if len(user_id) != 10 or not user_id.isdigit():
            print('Please check the length of your ID Number and re enter or please enter the right ID!')
        else:
            print(f'ID Successfully verified!, Welcome {user_name}')
            break

    print('Here is the list of candidates to choose from:')
    print()
    candidate_menu =[]
    candidate_menu.append('1. Sonny Klutsey - Hardware Development Party')
    candidate_menu.append('2. William Osiakwan - Software Development Party')
    candidate_menu.append('3. William Cyrus - Big Men\'s Party')
    candidate_menu.append('4. Micheal Adama - Food Party')
    for menu in candidate_menu:
        print(menu)
    print()
        
    while True:
        voter_choice=input('Please select one of the candidates above: ')
        if voter_choice =='1':
            print('You voted for the Hardware Development Party, your vote has been recorded!')
            break
        elif voter_choice =='2':
            print('You voted for the Software Development Party, your vote has been recorded!')
            break
        elif voter_choice =='3':
            print('You voted for the Big Men\'s Party, your vote has been recorded!')
            break
        elif voter_choice =='4':
            print('You voted for the Food Party, your vote has been recorded!')
            break
        else:
            print('Invalid vote, please select one candidate')