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

# 💣 Drop tabuľky ak existujú
cursor.execute("""
    DROP TABLE IF EXISTS shopping_list_items CASCADE;
    DROP TABLE IF EXISTS shopping_list CASCADE;
""")

# 🧱 1️⃣ Tabuľka shopping_list – One-to-One s users
cursor.execute("""
    CREATE TABLE shopping_list (
        id SERIAL PRIMARY KEY,
        user_id INT UNIQUE NOT NULL REFERENCES users(id) ON DELETE CASCADE
    );
""")

# 🧾 2️⃣ Tabuľka shopping_list_items – One-to-Many z shopping_list
cursor.execute("""
    CREATE TABLE shopping_list_items (
        id SERIAL PRIMARY KEY,
        shopping_list_id INT NOT NULL REFERENCES shopping_list(id) ON DELETE CASCADE,
        ingredient_id INT NOT NULL REFERENCES list_ingredients(id) ON DELETE CASCADE,
        mnozstvo NUMERIC(10,2) NOT NULL DEFAULT 1
    );
""")

# 👥 3️⃣ Vytvorenie shopping listov pre 5 používateľov
cursor.executemany("""
    INSERT INTO shopping_list (user_id)
    VALUES (%s);
""", [(1,), (2,), (3,), (4,), (5,)])

# 🛒 4️⃣ Pridanie položiek do jednotlivých listov
items = [
    # 🧍‍♂️ Janko (shopping_list.id = 1)
    (1, 5, 2),   # Múka
    (1, 1, 1),   # Mlieko
    (1, 2, 6),   # Vajce

    # 👩‍🦰 Mária (shopping_list.id = 2)
    (2, 3, 1),   # Cukor
    (2, 4, 1),   # Soľ

    # 👨‍🦱 Peter (shopping_list.id = 3)
    (3, 6, 1),   # Maslo
    (3, 7, 1),   # Olej

    # 👩 Lucia (shopping_list.id = 4)
    (4, 9, 1),   # Med
    (4, 10, 3),  # Jablko

    # 👨 Samuel (shopping_list.id = 5)
    (5, 5, 1),   # Múka
    (5, 1, 1),   # Mlieko
    (5, 2, 6)    # Vajce
]

cursor.executemany("""
    INSERT INTO shopping_list_items (shopping_list_id, ingredient_id, mnozstvo)
    VALUES (%s, %s, %s);
""", items)

connection.commit()
print("✅ Tables 'shopping_list' + 'shopping_list_items' created and filled successfully!")

cursor.close()
connection.close()
