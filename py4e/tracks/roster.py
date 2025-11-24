import json
import sqlite3

conn = sqlite3.connect('rosterdb.sqlite')
cur = conn.cursor()

# Do some setup
cur.executescript('''
DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Member;
DROP TABLE IF EXISTS Course;
DROP TABLE IF EXISTS Role; -- You can remove this if you truly don't need the Role table

CREATE TABLE User (
    id     INTEGER PRIMARY KEY,
    name   TEXT UNIQUE
);

CREATE TABLE Course (
    id     INTEGER PRIMARY KEY,
    title  TEXT UNIQUE
);

-- OPTIONAL: If you truly don't need a separate Role table, you can remove this.
-- If you DO need it for other roles (e.g., 'admin', 'instructor'), keep it,
-- but then your query would need to JOIN with it to get the name.
CREATE TABLE Role (
    id     INTEGER PRIMARY KEY,
    name   TEXT UNIQUE
);

CREATE TABLE Member (
    user_id     INTEGER,
    course_id   INTEGER,
    role        INTEGER, -- This column will now directly store 0 or 1
    PRIMARY KEY (user_id, course_id)
)
''')

fname = input('Enter file name: ')
if len(fname) < 1:
    fname = 'roster_data.json' # Or 'roster_data_sample.json' based on your file

str_data = open(fname).read()
json_data = json.loads(str_data)

for entry in json_data:

    name = entry[0]
    title = entry[1]
    raw_role_value = entry[2] # Capture the raw 0 or 1 from JSON

    print((name, title, raw_role_value)) # Added raw_role_value for debugging print

    cur.execute('''INSERT OR IGNORE INTO User (name)
        VALUES ( ? )''', ( name, ) )
    cur.execute('SELECT id FROM User WHERE name = ? ', (name, ))
    user_id = cur.fetchone()[0]

    cur.execute('''INSERT OR IGNORE INTO Course (title)
        VALUES ( ? )''', ( title, ) )
    cur.execute('SELECT id FROM Course WHERE title = ? ', (title, ))
    course_id = cur.fetchone()[0]

    # Directly insert the raw_role_value into the Member table
    cur.execute('''INSERT OR REPLACE INTO Member
        (user_id, course_id, role) VALUES ( ?, ?, ? )''',
        ( user_id, course_id, raw_role_value ) )
    
    # REMOVE THIS ENTIRE ROLE HANDLING BLOCK if you don't need Role table for 0/1 ---
    #The previous code to insert/lookup roles from the Role table is no longer needed
    #if you want the raw 0/1 in Member.role
    
    # cur.execute('''SELECT id FROM Role WHERE name = ? ''', (entry[2], ))
    # role_id = cur.fetchone()
    # if role_id is None:
    #     cur.execute('''INSERT INTO Role (name) VALUES ( ? )''', (entry[2], ))
    #     cur.execute('SELECT id FROM Role WHERE name = ? ', (entry[2], ))
    #     role_id = cur.fetchone()[0]
    # else:
    #     role_id = role_id[0]
    
    # cur.execute('''UPDATE Member SET role = ? WHERE user_id = ? AND course_id = ?''',
    #             (role_id, user_id, course_id))
    
    conn.commit()