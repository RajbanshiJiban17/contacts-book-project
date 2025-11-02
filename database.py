import sqlite3
import json
import csv

DB_Name = "contacts.db"

# connection database 
def get_connection():
    return sqlite3.connect(DB_Name)

# create table
def create_table():
    conn = sqlite3.connect("contacts.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contacts(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT
        )
    """)
    conn.commit()

# add contact 
def add_contact(name,phone,email):
    with get_connection() as conn:
        conn.execute("Insert into contacts(name,phone,email)values(?,?,?)",(name,phone,email))
        conn.commit()
        
# view contact
def view_all_contact(keyword):
    conn = sqlite3.connect("contacts.db")
    cur = conn.execute(
        "SELECT * FROM contacts WHERE name LIKE ? OR phone LIKE ? OR email LIKE ?",
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
    )
    data = cur.fetchall()
    conn.close()
    return data

# update contact
def update_contact(contact_id,name,phone,email):
    with get_connection() as conn:
        conn.execute("UPDATE contacts SET name=?, phone=?, email=? WHERE id=?",
                     (name,phone,email,contact_id))
        conn.commit()
# delete contact
def delete_contact(contact_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM contacts WHERE id=?",(contact_id,))
        conn.commit()
        
# Export Contacts to JSON ---
def export_to_json(filename="contacts_export.json"):
    data = view_all_contact(keyword="")
    contacts_list = []
    for c in data:
        contacts_list.append({"id": c[0], "name": c[1], "phone": c[2], "email": c[3]})
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(contacts_list, f, indent=4, ensure_ascii=False)
    return filename

# --- Import Contacts from JSON ---
def import_from_json(filename="contacts_export.json"):
    with open(filename, "r", encoding="utf-8") as f:
        contacts = json.load(f)
    with get_connection() as conn:
        for c in contacts:
            conn.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)", 
                         (c["name"], c["phone"], c["email"]))
        conn.commit()
    return len(contacts)

# --- Export to CSV ---
def export_to_csv(filename="contacts_export.csv"):
    data = view_all_contact(keyword="")
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "phone", "email"])
        writer.writerows(data)
    return filename

# --- Import from CSV ---
def import_from_csv(filename="contacts_export.csv"):
    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    with get_connection() as conn:
        for row in rows:
            conn.execute("INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                         (row["name"], row["phone"], row["email"]))
        conn.commit()
    return len(rows)
        
        
    