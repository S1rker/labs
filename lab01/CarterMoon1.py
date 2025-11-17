def vote_menu():
    # Display the vote menu options
    print("----------------------------------")
    print("VOTE MENU")
    print("----------------------------------")
    print("v: Vote")
    print("x: Exit")

    # Get user input and convert to lowercase for comparison
    option = input("Option: ").strip().lower()

    # Check to make sure the user has input a valid option
    while option not in ['v', 'x']:
        option = input("Invalid (v/x): ").strip().lower()

    return option

def candidate_menu():
    # Display the candidate menu options
    print("----------------------------------")
    print("CANDIDATE MENU")
    print("----------------------------------")
    print("1. Saruman")
    print("2. Gandlf")
    print("3. Radagast")
    print("4. Alatar")
    print("5. Pallando")
        
    # Get user input for candidate selection
    choice = input("Candidate: ").strip()

    # Check to make sure the user has input a valid option
    while choice not in ['1', '2', '3', '4', '5']:
        choice = input("Invalid (1/2/3/4/5): ").strip()
    
    # Print confirmation of vote
    if choice == '1': 
        print('Voted Saruman')
    elif choice == '2':
        print('Voted Gandlf')
    elif choice == '3':
        print('Voted Radagast')
    elif choice == '4':
        print('Voted Alatar')
    elif choice == '5':
        print('Voted Pallando')

    return choice
     

def main():
    # Initialize vote counts for each candidate
    saruman_votes = 0
    gandlf_votes = 0
    radagast_votes = 0
    alatar_votes = 0
    pallando_votes = 0

    # Start the voting loop
    notDone = True
    option = vote_menu()

    while notDone:
        # Check if option is either vote menu or exit
        if option == 'v':
            choice = candidate_menu()

            # Increment the vote count for the selected candidate
            if choice == '1':
                saruman_votes += 1
            elif choice == '2':
                gandlf_votes += 1
            elif choice == '3':
                radagast_votes += 1
            elif choice == '4':
                alatar_votes += 1
            elif choice == '5':
                pallando_votes += 1

            # Show the vote menu again
            option = vote_menu()

        elif option == 'x':
            # Exit the voting loop
            notDone = False
    total = saruman_votes + gandlf_votes + radagast_votes + alatar_votes + pallando_votes
    # Print the final vote counts
    print("--------------------------------------------------------------------")
    print("Saruman - {}, Gandlf - {}, Radagast - {}, Total - {}".format(
        saruman_votes, gandlf_votes, radagast_votes, total))
    print("--------------------------------------------------------------------")

if __name__ == "__main__":
    main()
