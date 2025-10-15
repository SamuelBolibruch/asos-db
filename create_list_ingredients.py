import psycopg2

try:
    # 🔹 1. Pripojenie k tvojej Aiven DB
    connection = psycopg2.connect(
        dbname="defaultdb",
        user="avnadmin",
        password="*",
        host="pg-365e0082-passpointapp-4054.e.aivencloud.com",
        port="15565",
        sslmode="require"
    )
    cursor = connection.cursor()
    print("✅ Connected to PostgreSQL!")

    # 🔹 2. Vymazanie starej tabuľky (ak existuje)
    cursor.execute("DROP TABLE IF EXISTS ingredients;")
    connection.commit()
    print("🗑️ Table 'ingredients' deleted (if existed).")

    # 🔹 3. Vytvorenie tabuľky na ingrediencie
    cursor.execute("""
        CREATE TABLE list_ingredients (
            id SERIAL PRIMARY KEY,
            nazov TEXT NOT NULL
        );
    """)
    connection.commit()
    print("📦 Table 'ingredients' created successfully.")

    # 🔹 4. Zoznam ingrediencií (20 rôznych)
    ingredients = [
        'Mlieko',
        'Vajce',
        'Cukor',
        'Soľ',
        'Múka',
        'Maslo',
        'Olej',
        'Kakao',
        'Med',
        'Jablko',
        'Banán',
        'Citrón',
        'Kuracie mäso',
        'Bravčové mäso',
        'Ryža',
        'Zemiaky',
        'Mrkva',
        'Cibuľa',
        'Cesnak',
        'Paradajka'
    ]

    # 🔹 5. Vloženie ingrediencií do tabuľky
    for item in ingredients:
        cursor.execute("INSERT INTO list_ingredients (nazov) VALUES (%s);", (item,))
    connection.commit()
    print(f"✅ Inserted {len(ingredients)} ingredients successfully!")

    # 🔹 6. Výpis vložených dát
    cursor.execute("SELECT * FROM list_ingredients ORDER BY id;")
    rows = cursor.fetchall()

    print("\n🥕 Ingrediencie v databáze:")
    for r in rows:
        print(f" - {r[0]}. {r[1]}")

except Exception as e:
    print("❌ Error:", e)

finally:
    if connection:
        cursor.close()
        connection.close()
        print("\n🔒 Connection closed.")
