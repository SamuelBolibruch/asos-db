import psycopg2
from datetime import date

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
cursor.execute("DROP TABLE IF EXISTS records CASCADE;")

# 🧱 Vytvorenie tabuľky records
cursor.execute("""
    CREATE TABLE records (
        id SERIAL PRIMARY KEY,
        user_id INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        food_id INT NOT NULL REFERENCES foods(id) ON DELETE CASCADE,
        day_time_id INT NOT NULL REFERENCES list_day_time(id) ON DELETE CASCADE,
        date DATE NOT NULL
    );
""")

# 🧩 Pridáme testovacie záznamy
records = [
    # 🧍‍♂️ Janko (id=1)
    (1, 1, 1, date(2025, 10, 15)),  # Palacinky - Raňajky
    (1, 2, 3, date(2025, 10, 15)),  # Praženica - Obed

    # 👩‍🦰 Mária (id=2)
    (2, 3, 3, date(2025, 10, 15)),  # Kuracie rizoto - Obed

    # 👨‍🦱 Peter (id=3)
    (3, 4, 5, date(2025, 10, 15)),  # Zemiaková kaša - Večera

    # 👩 Lucia (id=4)
    (4, 5, 1, date(2025, 10, 15)),  # Mrkvový šalát - Raňajky

    # 👨 Samuel (id=5)
    (5, 1, 2, date(2025, 10, 15))   # Palacinky - Desiata
]

cursor.executemany("""
    INSERT INTO records (user_id, food_id, day_time_id, date)
    VALUES (%s, %s, %s, %s);
""", records)

connection.commit()
print("✅ Table 'records' created and sample data inserted successfully!")

cursor.close()
connection.close()
