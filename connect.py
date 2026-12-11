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


#Show a list of countries that speak a given language and the number of speakers in said countries.
def search_language():
    name = input("Input language name: ")
    query = f"SELECT c.name, s.language, ROUND(c.population * s.percentage / 100) AS numberspeaker FROM spoken s JOIN country c ON c.code = s.country WHERE s.percentage IS NOT NULL AND s.language ILIKE '%{name}%' ORDER BY numberspeaker DESC;"
    cur.execute(query)
    result = cur.fetchall()

    for row in result:
        print(f"{row[0]} ({row[1]}) - {row[2]}")


def create_desert():
    desert_name = input("Input target/new desert name: ")
    new_desert = False;
    
    query = f"SELECT name FROM desert WHERE name = '{desert_name}';"
    cur.execute(query)
    result = cur.fetchone()

    if result is None:
        print("Desert name is new and will be added to deserts.")
        new_desert = True;
    else:
        print("Desert already exists therefore only a new province will be added.")

    while True:
        country = input("Input target country name: ")
        province = input("Input target province name: ")

        query = f"SELECT c.name, c.code, p.name FROM province p JOIN country c ON p.country = c.code WHERE c.name ILIKE '%{country}%' AND p.name ILIKE '%{province}%'"
        cur.execute(query)
        result = cur.fetchone()

        if result is None:
            print("That country and province combination does not exist, try again.")
        else:
            country_code = result[1]
            province_name = result[2]
            break;
    
    if new_desert:
        area = input("Input area: ")
        print("--input location--")
        coord1 = input("Input coordinate 1: ")
        coord2 = input("Input coordinate 2: ")

        query = f"INSERT INTO desert (name, area, coordinates) VALUES ('{desert_name}', {area}, ROW({coord1}, {coord2}));"
        cur.execute(query)

    query = f"INSERT INTO geo_desert (desert, country, province) VALUES ('{desert_name}', '{country_code}', '{province_name}');"
    cur.execute(query)

    conn.commit()
    print(f"Added {desert_name} to {province_name} ({country_code}).")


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
