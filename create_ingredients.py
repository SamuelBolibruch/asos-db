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

# 💣 Dropne starú tabuľku a ENUM, ak existujú
cursor.execute("DROP TABLE IF EXISTS ingredients CASCADE;")
cursor.execute("DROP TYPE IF EXISTS unit_type CASCADE;")

# 💡 ENUM typ s jednotkami ('g', 'ml', 'ks')
cursor.execute("""
    CREATE TYPE unit_type AS ENUM ('g', 'ml', 'ks');

    CREATE TABLE ingredients (
        id SERIAL PRIMARY KEY,
        food_id INT NOT NULL REFERENCES foods(id) ON DELETE CASCADE,
        ingredient_id INT NOT NULL REFERENCES list_ingredients(id) ON DELETE CASCADE,
        mnozstvo NUMERIC(10,2) NOT NULL,
        jednotka unit_type NOT NULL
    );
""")

# 🥞 Palacinky
cursor.execute("""
    INSERT INTO ingredients (food_id, ingredient_id, mnozstvo, jednotka) VALUES
    (1, 5, 250, 'g'),   -- Múka
    (1, 1, 200, 'ml'),  -- Mlieko
    (1, 2, 2, 'ks'),    -- Vajce
    (1, 3, 30, 'g'),    -- Cukor
    (1, 4, 2, 'g'),     -- Soľ
    (1, 7, 10, 'ml');   -- Olej
""")

# 🍳 Praženica
cursor.execute("""
    INSERT INTO ingredients (food_id, ingredient_id, mnozstvo, jednotka) VALUES
    (2, 2, 3, 'ks'),    -- Vajce
    (2, 6, 10, 'g'),    -- Maslo
    (2, 4, 1, 'g');     -- Soľ
""")

connection.commit()
print("✅ Table 'ingredients' recreated successfully with ENUM ('g','ml','ks') and sample data inserted!")

cursor.close()
connection.close()
