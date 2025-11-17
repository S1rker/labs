

def get_Scores():
    # Initialize an empty list to store scores
    scores = []

    # Prompt user for the total number of students
    numStudent = input("Total number of students: ")

    # Ensure the input is a digit
    while not numStudent.isdigit():
        numStudent = input("Total number of students: ")

    # Prompt user to enter scores separated by spaces
    score = input("Enter {} score(s): ".format(numStudent))
    scores = score.split(' ')
    length = len(scores)

    # Ensure the correct number of scores are entered
    while (length < int(numStudent)):
        score = input("Enter {} score(s): ".format(numStudent))
        scores = score.split(' ')
        length = len(scores)

    #ensures that if the user inputs more values that only the correct number are taken.
    if length > int(numStudent):
        scores = scores[0:length - 1]

    else:
        # Validate that all entered scores are digits
        for i in range(length):
            while (not scores[i].isdigit()):
                score = input("Enter {} score(s): ".format(numStudent))
                scores = score.split(' ')
                length = len(scores)

    # Return the list of scores as strings
    return scores

def score_finder(grade, bestScore):
    # Determine letter grade based on score difference from best score
    if int(grade) >= bestScore - 10:
        return 'A'
    elif int(grade) >= bestScore - 20:
        return 'B'
    elif int(grade) >= bestScore - 30:
        return 'C'
    elif int(grade) >= bestScore - 40:
        return 'D'
    else:
        return 'F'

def calc_Scores(scores):
    length = len(scores)
    bestScore = 0

    # Find the highest score
    for i in scores:
        if int(i) > bestScore:
            bestScore = int(i)
    
    # Print each student's score and grade
    for i in range(length):
        grade = score_finder(scores[i], bestScore)
        print('Student {} score is {} and grade is {}'.format(i+1, scores[i], grade))

    # Calculate and print the average score and its grade
    sum = 0
    for i in scores:
        sum += int(i) 
    avg = sum / length
        
    grade = score_finder(avg, bestScore)
    print('The average score is {:.2f}, a grade of {}'.format(avg, grade))

def main():
    # Get scores from user and calculate grades
    thing = get_Scores()
    calc_Scores(thing)

if __name__ == '__main__':
    main()
