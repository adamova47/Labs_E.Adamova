import time
import random
import string
import psycopg2

def random_text(length=10):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="oz",
    user="postgres",
    password=""
)

conn.autocommit = True
cur = conn.cursor()

duration = 5
count = 0
start = time.time()

while time.time() - start < duration:
    name = f"Generated doc {random_text(20)}"
    department = f"Department {random_text(10)}"
    amount = random.randint(0, 1_000_000)

    cur.execute(
        """
        INSERT INTO documents(name, type, created_at, department, contracted_amount)
        VALUES (%s, %s, now(), %s, %s)
        """,
        (name, "MyType", department, amount)
    )

    count += 1

end = time.time()
elapsed = end - start

print(f"Inserts: {count}")
print(f"Time: {elapsed:.2f} seconds")
print(f"Inserts per second: {count / elapsed:.2f}")

cur.close()
conn.close()