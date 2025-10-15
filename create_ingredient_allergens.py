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

# 💣 Drop starú tabuľku ak existuje
cursor.execute("DROP TABLE IF EXISTS ingredient_allergens CASCADE;")

# 🧱 Vytvorenie prepojovacej tabuľky (Many-to-Many)
cursor.execute("""
    CREATE TABLE ingredient_allergens (
        ingredient_id INT NOT NULL REFERENCES list_ingredients(id) ON DELETE CASCADE,
        allergen_id INT NOT NULL REFERENCES allergens(id) ON DELETE CASCADE,
        PRIMARY KEY (ingredient_id, allergen_id)
    );
""")

# 🧩 Priradenie alergénov k ingredienciám (príklady)
ingredient_allergens = [
    # Obilniny
    (5, 1),  # Múka → Obilniny obsahujúce lepok

    # Mliečne produkty
    (1, 7),  # Mlieko → Mlieko
    (6, 7),  # Maslo → Mlieko

    # Vajcia
    (2, 3),  # Vajce → Vajcia

    # Orechy / Arašidy
    (8, 8),  # Orechy → Orechy
    (5, 5),  # Múka → Arašidy (napr. ak obsahuje stopy)
    
    # Sója
    (9, 6),  # Sójový produkt → Sója (ak by si mal)
    
    # Ryby / Mäkkýše
    (14, 4), # Ryby → Ryby
    (20, 14) # Mäkkýše → Mäkkýše
]

cursor.executemany("""
    INSERT INTO ingredient_allergens (ingredient_id, allergen_id)
    VALUES (%s, %s);
""", ingredient_allergens)

connection.commit()
print("✅ Table 'ingredient_allergens' created and allergen links inserted successfully!")

cursor.close()
connection.close()
