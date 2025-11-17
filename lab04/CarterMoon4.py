def fileInput():
    # Read all lines from the input file
    with open("input.txt", 'r') as rd:
        lines = rd.readlines()

    # Build a simple list of raw lines (preserves original behavior)
    raw_lines = []
    for line in lines:
        raw_lines.append(line)

    holder = ''
    data = []

    # Iterate through the collected lines and extract those that start with 'From '
    for i in range(len(raw_lines)):
        if raw_lines[i].startswith('From '):
            holder = raw_lines[i].strip()
            # Strip the leading 'From ' and split the rest into fields
            data.append(holder[5:].split(' '))

    # Get counts of email occurrences
    count = check(data)
    return count, data


def check(data):
    savedEmails = {}
    for line in data:
        # Defensive: skip malformed lines
        if not line:
            continue
        email = line[0]
        if email in savedEmails:
            savedEmails[email] += 1
        else:
            savedEmails[email] = 1
    return savedEmails

def txtFileOutput(thing):
    # Prepare a reversed dict to pop items in (rough) reverse insertion order
    test = dict(reversed(list(thing.items())))
    counts = list(thing.values())
    total = 0

    # Write a human-readable summary to output.txt
    with open('output.txt', 'w') as rd:
        # Header line - align 'Count' on the right
        rd.write(f"Email {'- Count':>42}\n")
        for i in range(len(counts)):
            # Pop one (email, count) pair from the reversed dict
            y = test.popitem()
            length = len(y[0])
            # Write email, spaces to align, and the count with a leading '- '
            rd.write(f"{y[0]}{' '*(41-length)}{'- '+str(y[1])} \n")
            total += y[1]
        rd.write("-"*49 + '\n')
        rd.write(f"Total emails{' '*29}- {total}")


def csvFileOutput(data):
    # Export parsed data to CSV; fields are written in a fixed order
    with open("output.csv", 'w') as rd:
        rd.write('Email,Day,Date,Month,Year,Time')
        for line in data:
            # Defensive: ensure the line has enough fields before writing
            if len(line) >= 7:
                rd.write(f"\n{line[0]},{line[1]},{line[4]},{line[2]},{line[6]},{line[5]}")
            else:
                # Write available fields and leave missing ones blank
                rd.write(f"\n{','.join(line)}")


if __name__ == '__main__':
    count, data = fileInput()
    txtFileOutput(count)
    csvFileOutput(data)
