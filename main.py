import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
import database
from tkinter import filedialog
import os

# Initialize DB
database.create_table()

# Window
root = ttk.Window(themename="darkly")  # modern dark theme
root.title("Contact Book – Modern Edition")
root.geometry("700x500")

# ---------- Frames ----------

top_frame = ttk.Frame(root,padding=10)
top_frame.pack(fill=X)

form_frame = ttk.Labelframe(root, text="Add / Update Contact", padding=10)
form_frame.pack(fill=X, padx=10, pady=5)

table_frame = ttk.Frame(root, padding=10)
# ---------- Search Bar ----------

search_bar = ttk.StringVar()



def on_search(*args):
    keyword = search_bar.get()
    contacts = database.view_all_contact(keyword) if keyword else database.view_all_contact(keyword)
    refresh_table(contacts)
    
ttk.Label(top_frame, text="Search:", bootstyle="info").pack(side=LEFT, padx=5)
search_entry = ttk.Entry(top_frame, textvariable=search_bar, width=30)
search_entry.pack(side=LEFT, padx=5)
search_bar.trace("w", on_search)

# ---------- Input Fields ----------

ttk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky=W, pady=5)
ttk.Label(form_frame, text="Phone:").grid(row=1, column=0, sticky=W, pady=5)
ttk.Label(form_frame, text="Email:").grid(row=2, column=0, sticky=W, pady=5)

name_entry = ttk.Entry(form_frame, width=30)
phone_entry = ttk.Entry(form_frame, width=30)
email_entry = ttk.Entry(form_frame, width=30)

name_entry.grid(row=0, column=1, padx=5)
phone_entry.grid(row=1, column=1, padx=5)
email_entry.grid(row=2, column=1, padx=5)

# ---------- Button Functions ----------

def refresh_table(data=None):
    for row in tree.get_children():
        tree.delete(row)
        
    data = data or database.view_all_contact('keyword')
    for contact in data:
        tree.insert("","end",values=contact)
        
def clear_entries():
    name_entry.delete(0,END)
    phone_entry.delete(0,END)
    email_entry.delete(0,END)
    
def add_contact():
    name,phone,email = name_entry.get(),phone_entry.get(),email_entry.get()
    #database.add_contact(name, phone, email)
    if not (name and phone and email):
        messagebox.showwarning("Error","Please Fill the Information:")
        return
    database.add_contact(name,phone,email)
    messagebox.showinfo("Sucess","Sucessfull Add.")
    refresh_table()
    clear_entries()
    
def update_contact():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Search","Search of Update.")
        return
    contact_id = tree.item(selected[0])["values"][0]
    database.update_contact(contact_id, name_entry.get(), phone_entry.get(), email_entry.get())
    messagebox.showinfo("Update", "Sucessful Update..")
    refresh_table()
    clear_entries()
    
def delete_contact():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Filter", "Serach Contact")
        return
    contact_id = tree.item(selected[0])["values"][0]
    database.delete_contact(contact_id)
    messagebox.showinfo("Delete", "Delete Sucessfull")
    refresh_table()
    
def on_select(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        name_entry.delete(0, END)
        phone_entry.delete(0, END)
        email_entry.delete(0, END)
        name_entry.insert(0, values[1])
        phone_entry.insert(0, values[2])
        email_entry.insert(0, values[3])
        
# ---------- Buttons ----------

btn_frame = ttk.Frame(form_frame)
btn_frame.grid(row=0, column=2, rowspan=3, padx=10)

ttk.Button(btn_frame, text="➕ ADD", bootstyle=SUCCESS, width=12, command=add_contact).grid(row=0, column=0, pady=3)
##ttk.Button(btn_frame,text="💾Save", bootstyle=SUCCESS, width=12, command=on_select ).grid(row=1,column=0,pady=3),
ttk.Button(btn_frame, text="✏️ UPDATE", bootstyle=INFO, width=12, command=update_contact).grid(row=1, column=0, pady=3)
ttk.Button(btn_frame, text="🗑️ DELETE", bootstyle=DANGER, width=12, command=delete_contact).grid(row=2, column=0, pady=3)

# ---------- Table ----------

cols = ['id','name','phone','email']
tree = ttk.Treeview(table_frame,columns=cols,show='headings',bootstyle='PRIMARY')

for col in cols:
    tree.heading(col,text=col.capitalize())
    
tree.column("id", width=50, anchor=CENTER)
tree.pack(fill=BOTH, expand=True, padx=5, pady=5)

tree.bind("<<TreeviewSelect>>", on_select)



refresh_table()



# ---------- Import/Export Functions ----------
def export_json():
    filename = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files","*.json")])
    if filename:
        database.export_to_json(filename)
        messagebox.showinfo(" Exported", f"Contacts saved to {os.path.basename(filename)}")

def import_json():
    filename = filedialog.askopenfilename(filetypes=[("JSON files","*.json")])
    if filename:
        count = database.import_from_json(filename)
        messagebox.showinfo(" Imported", f"{count} contacts imported successfully.")
        refresh_table()

def export_csv():
    filename = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files","*.csv")])
    if filename:
        database.export_to_csv(filename)
        messagebox.showinfo("Exported", f"Contacts saved to {os.path.basename(filename)}")

def import_csv():
    filename = filedialog.askopenfilename(filetypes=[("CSV files","*.csv")])
    if filename:
        count = database.import_from_csv(filename)
        messagebox.showinfo(" Imported", f"{count} contacts imported successfully.")
        # ---------- Import/Export Buttons ----------
export_frame = ttk.Frame(root, padding=10)
export_frame.pack(fill=X)

ttk.Button(export_frame, text="⬆️ Export JSON", bootstyle=INFO, width=15,command=export_json).pack(side=LEFT, padx=5)
ttk.Button(export_frame, text="⬆️ Export CSV", bootstyle=INFO, width=15, command=export_csv).pack(side=LEFT, padx=5)
ttk.Button(export_frame, text="⬇️ Import JSON", bootstyle=SUCCESS, width=15, command=import_json).pack(side=LEFT, padx=5)
ttk.Button(export_frame, text="⬇️ Import CSV", bootstyle=SUCCESS, width=15, command=import_csv).pack(side=LEFT, padx=5)

table_frame.pack(fill=BOTH, expand=True)
refresh_table()


root.mainloop()

    