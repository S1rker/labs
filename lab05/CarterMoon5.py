from pathlib import Path
import os.path

def fileInput(userFile=''):
    # Prompt the user for the input filename (file must be in 'files/' folder)
    # handles if the file does not exist and prompts for a new one.
    # is able to handle different mechines file pathing systems.
    notDone = True
    userFile = input("Enter file path(start in files folder): ").strip(' ')
    while notDone:
        try:
            with open(f'{Path('files').joinpath(userFile)}', 'r') as rd:
                lines = rd.readlines()
        except FileNotFoundError:
            print("File does not exist!")
            userFile = input("Enter file path: ").strip(' ')
        else:
            notDone = False

    # Copy the read lines into a simple list (keeps the original style)
    raw_lines = []
    for line in lines:
        raw_lines.append(line)

    holder = ''
    data = []

    # Find lines that begin with 'From ' and grabs what is after.
    # strips the leading 'From ' and splits the remainder
    for i in range(len(raw_lines)):
        if raw_lines[i].startswith('From '):
            holder = raw_lines[i].strip()
            data.append(holder[5:].split(' '))

    # Next, find lines that begin with 'X-DSPAM-Confidence: ' and append the
    # Confidence value into the original list.
    j = 0
    for i in range(len(raw_lines)):
        if raw_lines[i].startswith('X-DSPAM-Confidence: '):
            holder = raw_lines[i].strip()
            data[j].append(holder[20:])
            j += 1

    return data



def csvFileOutput(data):
    # Ensure there is at least one confidence value in every line of data.
    # raises a ZeroDivisionError if not all lines have confidence values.
    for i in range(len(data)):
        if len(data[i]) < 7:
            raise ZeroDivisionError


    # Ask where to write the CSV (file will be placed inside `files/`) 
    # is able to handle different mechines file pathing systems.
    outputFile = input("Enter output file name (with .csv extension): ").strip(' ')

    overwrite = ''  
    notDone = True
    # If the output file already exists, ask the user whether to overwrite
    while notDone:
        #if n (not overwriting) and the file exists, ask for a new name
        if overwrite == 'n':
            outputFile = input("Enter output file name (with .csv extension): ").strip(' ')
        #if y (overwriting) and the file does exist, overwrite it.
        elif overwrite == 'y':
            notDone = False
        #if the file does not exist countinue to write it.
        if not os.path.isfile(f"{Path('files').joinpath(outputFile)}"):
            notDone = False
        # Check if the file exists only if overwrite choice hasn't been made yet
        if os.path.isfile(f"{Path('files').joinpath(outputFile)}"):
            overwrite = input("the file already exists. Do you want to overwrite it (y/n)?").strip(' ').lower()
        while overwrite not in ('y','n'):
            overwrite = input("Please enter 'y' for yes or 'n' for no: ").strip(' ').lower()

    average = 0

    #writes the data to the csv file. In order of Email, Time, confidence
    #is able to handle different mechines file pathing systems.
    #as well as calculating the average confidence value.
    #export data into "files/" folder
    with open(f"{Path('files').joinpath(outputFile)}", 'w') as rd:
        rd.write('Email,Time,confidence')
        for line in data:
            # Defensive: ensure the line has enough fields before writing
            if len(line) >= 7:
                rd.write(f"\n{line[0]},{line[5]},{str(line[7])}")
            else:
                # Write available fields and leave missing ones blank
                rd.write(f"\n{','.join(line)}")
            average += float(line[7])
        average =  average / (len(data))
        rd.write(f'\n,Average,{average:.4f}')

    print("Data stored!")


if __name__ == "__main__":
    #handles if there are no confidence values present
    data = fileInput()
    try:
        csvFileOutput(data)
    except ZeroDivisionError:
        print("No Confidence values present!")