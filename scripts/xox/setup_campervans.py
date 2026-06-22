# scripts/setup_campervans.py

from app.db import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS campervans (
    id SERIAL PRIMARY KEY,
    name TEXT,
    location TEXT,
    capacity INT,
    price_per_day INT
);
""")

cur.execute("""
INSERT INTO campervans (name, location, capacity, price_per_day)
VALUES
('Family Cruiser', 'Goa', 4, 4500),
('Luxury Van', 'Goa', 6, 8000),
('Budget Camper', 'Manali', 2, 3000);
""")

conn.commit()

cur.close()
conn.close()

print("Campervans table created and sample data inserted.")