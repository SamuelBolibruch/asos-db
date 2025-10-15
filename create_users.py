import psycopg2

connection = psycopg2.connect(
    user="avnadmin",
    dbname="defaultdb",
    password="*",
    host="pg-365e0082-passpointapp-4054.e.aivencloud.com",
    port="15565",
    sslmode="require"
)
cursor = connection.cursor()

# 💣 Drop ak existuje
cursor.execute("DROP TABLE IF EXISTS users CASCADE;")

# 🧱 Vytvorenie tabuľky users
cursor.execute("""
    CREATE TABLE users (
        id SERIAL PRIMARY KEY,
        email TEXT UNIQUE NOT NULL,
        heslo TEXT NOT NULL,
        meno TEXT NOT NULL,
        priezvisko TEXT NOT NULL
    );
""")

# 👥 Vloženie 5 používateľov
users = [
    ("janko.novak@example.com", "heslo123", "Janko", "Novák"),
    ("maria.kovacova@example.com", "tajneheslo", "Mária", "Kováčová"),
    ("peter.horvat@example.com", "123456", "Peter", "Horváth"),
    ("lucia.benesova@example.com", "lucia2025", "Lucia", "Benešová"),
    ("samuel.bolibruch@example.com", "samopass", "Samuel", "Bolibruch")
]

cursor.executemany("""
    INSERT INTO users (email, heslo, meno, priezvisko)
    VALUES (%s, %s, %s, %s);
""", users)

connection.commit()
print("✅ Table 'users' created and 5 users inserted successfully!")

cursor.close()
connection.close()
