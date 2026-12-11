import psycopg2

"""
Note: It's essential never to include database credentials in code pushed to GitHub. 
Instead, sensitive information should be stored securely and accessed through environment variables or similar. 
However, in this particular exercise, we are allowing it for simplicity, as the focus is on a different aspect.
Remember to follow best practices for secure coding in production environments.
"""

# Acquire a connection to the database by specifying the credentials.
conn = psycopg2.connect(
    host="psql-dd1368-ht26.sys.kth.se", 
    database="timhedl_lab4",
    user="timhedl",
    password="tZSXGhEt")
print(conn)

# Create a cursor. The cursor allows you to execute database queries.
cur = conn.cursor()


# Simple function to get all books with a specific genre.
def get_book_title_by_genre():
    genre = input("Please enter a genre: ")
    query = f"SELECT books.title FROM books LEFT JOIN genre ON books.bookid = genre.bookid WHERE genre.genre = '{genre}'"
    cur.execute(query)
    result = cur.fetchall()
    titles = [row[0] for row in result]

    print(titles)

def search_airports():
    search_type = input("Search for airport using (1) their name or (2) their IATA code: ")

    if search_type == "1":
        name = input("Input airport name: ")
        query = f"SELECT name, iatacode, country FROM airport WHERE name ILIKE '%{name}%'"
    elif search_type == "2":
        iata = input("Input airport IATA: ")
        query = f"SELECT name, iatacode, country FROM airport WHERE iatacode ILIKE '%{iata}%'"
    else:
        print("Incorrect input")
        return

    cur.execute(query)
    result = cur.fetchall()

    for row in result:
        print(f"{row[0]} ({row[1]}) - {row[2]}")

def search_language():
    search_type = input("Search for airport using (1) their name or (2) their IATA code: ")

    if search_type == "1":
        name = input("Input airport name: ")
        query = f"SELECT name, iatacode, country FROM airport WHERE name ILIKE '%{name}%'"
    elif search_type == "2":
        iata = input("Input airport IATA: ")
        query = f"SELECT name, iatacode, country FROM airport WHERE iatacode ILIKE '%{iata}%'"
    else:
        print("Incorrect input")
        return

    cur.execute(query)
    result = cur.fetchall()

    for row in result:
        print(f"{row[0]} ({row[1]}) - {row[2]}")


def create_desert():
    pass


if __name__ == "__main__":
    while True:
        print("\n--commands--")
        print("(1) search for airport")
        print("(2) show all countries that speak a language and the amounts in those countries")
        print("(3) create a new desert in a given province")
        print("(4) quit")

        choice = input("Input: ")

        if choice == "1":
            search_airports()
        elif choice == "2":
            search_language()
        elif choice == "3":
            create_desert()
        elif choice == "4":
            break
        else:
            print("Invalid input, only write the number")

    conn.close()      
    
conn.close()
