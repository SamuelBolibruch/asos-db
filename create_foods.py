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

# 🔹 1️⃣ Vytvorenie tabuľky foods (jedlá)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS foods (
        id SERIAL PRIMARY KEY,
        nazov TEXT NOT NULL,
        popis TEXT NULL
    );
""")

# 🔹 2️⃣ Zoznam jedál (názov, popis)
foods = [
    ("Palacinky", "Tradičné sladké palacinky s mliekom, múkou a vajcami."),
    ("Praženica", "Jednoduché miešané vajcia na masle alebo oleji."),
    ("Kuracie rizoto", "Rizoto s kuracím mäsom, ryžou a zeleninou."),
    ("Zemiaková kaša", "Klasická kaša zo zemiakov, masla a mlieka."),
    ("Mrkvový šalát", "Čerstvo nastrúhaná mrkva s medom a citrónom."),
    ("Omeleta", "Vajcia s mliekom a zeleninou opečené na masle."),
    ("Bravčový guláš", "Tradičné bravčové mäso dusené s cibuľou a paprikou."),
    ("Citrónový koláč", "Sladký koláč s citrónom, cukrom a vajcami."),
    ("Jablkový koláč", "Dezert s jablkami, cukrom a škoricou."),
    ("Zeleninová polievka", "Polievka z mrkvy, zemiakov, cibule a korenín.")
]

# 🔹 3️⃣ Vloženie dát (ak tam ešte nie sú)
cursor.executemany("""
    INSERT INTO foods (nazov, popis)
    VALUES (%s, %s)
    ON CONFLICT DO NOTHING;
""", foods)

connection.commit()
print(f"✅ Table 'foods' created and {len(foods)} records inserted successfully!")

cursor.close()
connection.close()
