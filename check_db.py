#!/usr/bin/env python
import sqlite3

conn = sqlite3.connect('instance/diary.db')
cursor = conn.cursor()

# Check User table
print("=== USUARIOS ===")
cursor.execute("SELECT * FROM user;")
users = cursor.fetchall()
print(f"Columnas: id, email, password")
for user in users:
    print(user)

# Check Card table
print("\n=== TARJETAS ===")
cursor.execute("SELECT * FROM card;")
cards = cursor.fetchall()
print(f"Columnas: id, title, subtitle, text")
for card in cards:
    print(card)

conn.close()
