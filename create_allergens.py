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

    # 🔹 2. Vymazanie starej tabuľky, ak existuje
    cursor.execute("DROP TABLE IF EXISTS alergeny;")
    connection.commit()
    print("🗑️ Table 'alergeny' deleted (if existed).")

    # 🔹 3. Vytvorenie novej tabuľky s anglickým názvom
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS allergens (
            id SERIAL PRIMARY KEY,
            nazov TEXT NOT NULL
        );
    """)
    connection.commit()
    print("📦 Table 'allergens' created successfully.")

    # 🔹 4. Zoznam 14 hlavných alergénov (po slovensky)
    allergens = [
        'Obilniny obsahujúce lepok',
        'Kôrovce',
        'Vajcia',
        'Ryby',
        'Arašidy',
        'Sója',
        'Mlieko',
        'Orechy',
        'Zeler',
        'Horčica',
        'Sezamové semená',
        'Oxid siričitý a siričitany',
        'Vlčí bôb (lupina)',
        'Mäkkýše'
    ]

    # 🔹 5. Vloženie dát
    for item in allergens:
        cursor.execute("INSERT INTO allergens (nazov) VALUES (%s);", (item,))
    connection.commit()
    print(f"✅ Inserted {len(allergens)} allergens into 'allergens' table successfully!")

    # 🔹 6. Skontroluj vložené dáta
    cursor.execute("SELECT * FROM allergens ORDER BY id;")
    rows = cursor.fetchall()

    print("\n📋 Aktuálne alergény v databáze:")
    for r in rows:
        print(f" - {r[0]}. {r[1]}")

except Exception as e:
    print("❌ Error:", e)

finally:
    if connection:
        cursor.close()
        connection.close()
        print("\n🔒 Connection closed.")
