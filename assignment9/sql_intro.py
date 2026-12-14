import sqlite3
def add_publisher(cursor, name):
    cursor.execute(
        "SELECT publisher_id FROM publishers WHERE name = ?",
        (name,)
    )
    result = cursor.fetchone()

    if result:
        return result[0]

    cursor.execute(
        "INSERT INTO publishers (name) VALUES (?)",
        (name,)
    )
    return cursor.lastrowid


def add_magazine(cursor, name, publisher_id):
    cursor.execute(
        "SELECT magazine_id FROM magazines WHERE name = ?",
        (name,)
    )
    result = cursor.fetchone()

    if result:
        return result[0]

    cursor.execute(
        "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
        (name, publisher_id)
    )
    return cursor.lastrowid


def add_subscriber(cursor, name, address):
    cursor.execute(
        "SELECT subscriber_id FROM subscribers WHERE name = ? AND address = ?",
        (name, address)
    )
    result = cursor.fetchone()

    if result:
        return result[0]

    cursor.execute(
        "INSERT INTO subscribers (name, address) VALUES (?, ?)",
        (name, address)
    )
    return cursor.lastrowid


def add_subscription(cursor, subscriber_id, magazine_id, expiration_date):
    cursor.execute(
        """SELECT subscription_id FROM subscriptions
        WHERE subscriber_id = ? AND magazine_id = ?""",
        (subscriber_id, magazine_id)
    )

    if cursor.fetchone():
        return

    cursor.execute(
        """INSERT INTO subscriptions
        (subscriber_id, magazine_id, expiration_date)
        VALUES (?, ?, ?)""",
        (subscriber_id, magazine_id, expiration_date)
    )
conn = None

try:
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys = 1")
    print("Database created and connected successfully.")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
            publisher_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            publisher_id INTEGER NOT NULL,
            FOREIGN KEY (publisher_id)
                REFERENCES publishers(publisher_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            UNIQUE (name, address)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            subscriber_id INTEGER NOT NULL,
            magazine_id INTEGER NOT NULL,
            expiration_date TEXT NOT NULL,
            FOREIGN KEY (subscriber_id)
                REFERENCES subscribers(subscriber_id),
            FOREIGN KEY (magazine_id)
                REFERENCES magazines(magazine_id),
            UNIQUE (subscriber_id, magazine_id)
        )
    """)

    conn.commit()
    print("Tables created successfully.")
    p1 = add_publisher(cursor, "Publisher A")
    p2 = add_publisher(cursor, "Publisher B")
    p3 = add_publisher(cursor, "Publisher C")

    m1 = add_magazine(cursor, "Travel Hacks", p1)
    m2 = add_magazine(cursor, "Bob's Fashion", p1)
    m3 = add_magazine(cursor, "Happy Today", p1)

    s1 = add_subscriber(cursor, "Alex", "100 Main Street")
    s2 = add_subscriber(cursor, "Julian", "300 Gage Street")
    s3 = add_subscriber(cursor, "Jim", "200 Kenny Street")

    add_subscription(cursor, s1, m1, "2027-12-01")
    add_subscription(cursor, s2, m2, "2027-12-01")
    add_subscription(cursor, s3, m1, "2027-12-01")
    add_subscription(cursor, s1, m3, "2027-12-01")

    conn.commit()

    print("Sample data added successfully.")
    print("\nAll subscribers:")
    cursor.execute("SELECT * FROM subscribers")

    for row in cursor.fetchall():
        print(row)

    # Retrieve magazines sorted by name
    print("\nMagazines sorted by name:")
    cursor.execute("SELECT * FROM magazines ORDER BY name")

    for row in cursor.fetchall():
        print(row)

    # Retrieve magazines from Publisher A
    print("\nMagazines from Publisher A:")
    cursor.execute("""
        SELECT magazines.name, publishers.name
        FROM magazines
        JOIN publishers
        ON magazines.publisher_id = publishers.publisher_id
        WHERE publishers.name = ?
    """, ("Publisher A",))

    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as error:
    print(f"Database error: {error}")

finally:
    if conn is not None:
        conn.close()
