import psycopg2

try:
    # 🔹 1. Pripojenie k Aiven PostgreSQL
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
    cursor.execute("DROP TABLE IF EXISTS list_day_time;")
    connection.commit()
    print("🗑️ Table 'list_day_time' deleted (if existed).")

    # 🔹 3. Vytvorenie novej tabuľky
    cursor.execute("""
        CREATE TABLE list_day_time (
            id SERIAL PRIMARY KEY,
            nazov TEXT NOT NULL
        );
    """)
    connection.commit()
    print("📦 Table 'list_day_time' created successfully.")

    # 🔹 4. Zoznam častí dňa (po slovensky)
    day_times = [
        'Raňajky',
        'Desiata',
        'Obed',
        'Olovrant',
        'Večera',
        'Neskorá večera'
    ]

    # 🔹 5. Vloženie dát do tabuľky
    for item in day_times:
        cursor.execute("INSERT INTO list_day_time (nazov) VALUES (%s);", (item,))
    connection.commit()
    print(f"✅ Inserted {len(day_times)} time slots successfully!")

    # 🔹 6. Výpis vložených dát
    cursor.execute("SELECT * FROM list_day_time ORDER BY id;")
    rows = cursor.fetchall()

    print("\n🕒 Časti dňa v databáze:")
    for r in rows:
        print(f" - {r[0]}. {r[1]}")

except Exception as e:
    print("❌ Error:", e)

finally:
    if connection:
        cursor.close()
        connection.close()
        print("\n🔒 Connection closed.")
