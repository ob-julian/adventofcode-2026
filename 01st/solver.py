import os
import psycopg2

cnx = psycopg2.connect(
    host="127.0.0.1",
    port=5432,
    dbname="a1",
    user="postgres",
    password="password",
)

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return [int(line) for line in f.read().splitlines()]

def setup_database(input_lines):
    cur = cnx.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS one (id serial PRIMARY KEY, num integer)")
    cur.executemany(
        "INSERT INTO one (num) VALUES (%s)",
        [(line,) for line in input_lines],
    )
    cnx.commit()

def teardown_database():
    cur = cnx.cursor()
    cur.execute("DROP TABLE IF EXISTS one")
    cnx.commit()
    cur.close()

def solver1():
    cur = cnx.cursor()        
    cur.execute("SELECT count(num) as amount, max(num) as num FROM one GROUP BY num ORDER BY amount DESC LIMIT 3")
    lines = cur.fetchall()
    res = 1
    for line in lines:
        res *= line[1]
    return res
    

def solver2():
    cur = cnx.cursor()        
    cur.execute("SELECT count(num) as amount, max(num) as num FROM one GROUP BY num ORDER BY amount ASC LIMIT 3")
    lines = cur.fetchall()
    res = 1
    for line in lines:
        res *= line[1]
    return res

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 1")
    setup_database(INPUT)
    print("Solution for Part 1:", solver1())
    print("Solution for Part 2:", solver2())
    teardown_database()