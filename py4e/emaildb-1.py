import sqlite3

# Connect to the SQLite database. If it doesn't exist, it will be created.
conn = sqlite3.connect('emaildb.sqlite')
# Create a cursor object to execute SQL commands
cur = conn.cursor()

# Drop the 'Counts' table if it already exists to start fresh each time
cur.execute('DROP TABLE IF EXISTS Counts')

# Create the 'Counts' table with two columns: 'org' (TEXT) and 'count' (INTEGER)
cur.execute('''
CREATE TABLE Counts (org TEXT, count INTEGER)''')

# Prompt the user for a file name. Use 'mbox-short.txt' as a default if no input.
fname = input('Enter file name: ')
if (len(fname) < 1):
    fname = 'mbox-short.txt'

# Open the specified file for reading
fh = open(fname)

# Iterate through each line in the file
for line in fh:
    # Skip lines that do not start with 'From: '
    if not line.startswith('From: '):
        continue
    # Split the line into pieces based on whitespace
    pieces = line.split()
    # The email address is the second piece (index 1)
    email = pieces[1]
    # Extract the organization (domain) from the email address
    # by splitting at '@' and taking the second part (index 1)
    org = email.split('@')[1]

    # Check if the organization already exists in the 'Counts' table
    cur.execute('SELECT count FROM Counts WHERE org = ? ', (org,))
    # Fetch the first (and only) row that matches the query
    row = cur.fetchone()

    # If the organization is not found (row is None), insert a new record
    if row is None:
        cur.execute('''INSERT INTO Counts (org, count)
                VALUES (?, 1)''', (org,))
    # If the organization exists, update its count by incrementing it
    else:
        cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?',
                    (org,))
    # Commit the current transaction to save changes to the database
    conn.commit()

# SQL query to select organizations and their counts, ordered by count in descending order,
# and limit the results to the top 10
sqlstr = 'SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10'

# Execute the query and iterate through the results
for row in cur.execute(sqlstr):
    # Print the organization and its count
    print(str(row[0]), row[1])

# Close the cursor and the database connection
cur.close()
