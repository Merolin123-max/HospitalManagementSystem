
# Importing required modules
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from PIL import Image, ImageTk

# Function to connect to MySQL
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sheni@_12345",
        database="shenidb"
    )

# Function to save patient data
def save_patient():
    data = (
        entry_id.get(),
        entry_name.get(),
        entry_father.get(),
        entry_dob.get(),
        gender_var.get(),
        text_address.get("1.0", tk.END).strip(),
        entry_disease.get(),
        entry_mobile.get(),
        entry_email.get()
    )
    if all(data):
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO patients (id, name, father_name, dob, gender, address, disease, mobile, email)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, data)
        conn.commit()
        conn.close()
        messagebox.showinfo("Saved", "Patient record saved.")
        clear_fields()
    else:
        messagebox.showwarning("Input Error", "Please fill all fields.")

# Function to delete patient record
def delete_patient():
    pid = entry_id.get()
    if pid:
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM patients WHERE id = %s", (pid,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Deleted", "Record deleted.")
        clear_fields()
    else:
        messagebox.showwarning("Missing ID", "Enter ID to delete.")

# Function to modify patient record
def modify_patient():
    data = (
        entry_name.get(),
        entry_father.get(),
        entry_dob.get(),
        gender_var.get(),
        text_address.get("1.0", tk.END).strip(),
        entry_disease.get(),
        entry_mobile.get(),
        entry_email.get(),
        entry_id.get()
    )
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE patients SET name=%s, father_name=%s, dob=%s, gender=%s,
        address=%s, disease=%s, mobile=%s, email=%s WHERE id=%s
    """, data)
    conn.commit()
    conn.close()
    messagebox.showinfo("Modified", "Record updated.")
    clear_fields()

# Function to clear input fields
def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_father.delete(0, tk.END)
    entry_dob.delete(0, tk.END)
    gender_var.set(None)
    text_address.delete("1.0", tk.END)
    entry_disease.delete(0, tk.END)
    entry_mobile.delete(0, tk.END)
    entry_email.delete(0, tk.END)

# Function to exit the application
def exit_app():
    root.destroy()

# Creating the main root window
root = tk.Tk()

# Loading and setting the background image
bg_image = Image.open("background.jpg")
bg_image = bg_image.resize((1824, 800), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

# Adding background label
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Setting window properties
root.title("Hospital Management System")
root.geometry("800x600")

# Creating the main frame
main_frame = tk.Frame(root, bg="white", bd=2)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

# Adding title label
tk.Label(main_frame, text="Hospital Patient Registration", font=("Arial", 16, "italic"), fg="black", bg="white").grid(row=0, column=0, columnspan=2, pady=(10, 20))

# Creating labels for input fields
labels = ["Patient Number", "Name", "Father’s Name", "Date of Birth", "Gender", "Address", "Disease", "Mobile", "Email"]
for i, text in enumerate(labels):
    tk.Label(main_frame, text=text, font=("Arial", 10), bg="white").grid(row=i+1, column=0, sticky="e", padx=20, pady=10)

# Defining entry fields
entry_width = 50
entry_id = tk.Entry(main_frame, width=entry_width)
entry_name = tk.Entry(main_frame, width=entry_width)
entry_father = tk.Entry(main_frame, width=entry_width)
entry_dob = tk.Entry(main_frame, width=entry_width)
entry_disease = tk.Entry(main_frame, width=entry_width)
entry_mobile = tk.Entry(main_frame, width=entry_width)
entry_email = tk.Entry(main_frame, width=entry_width)

# Defining text box for address
text_address = tk.Text(main_frame, height=2, width=entry_width)

# Placing input fields on the grid
entry_id.grid(row=1, column=1)
entry_name.grid(row=2, column=1)
entry_father.grid(row=3, column=1)
entry_dob.grid(row=4, column=1)

# Defining gender selection radio buttons
gender_var = tk.StringVar()
tk.Radiobutton(main_frame, text="Male", variable=gender_var, value="Male", bg="white").grid(row=5, column=1, sticky="w")
tk.Radiobutton(main_frame, text="Female", variable=gender_var, value="Female", bg="white").grid(row=5, column=1, sticky="e")

# Placing address text box
text_address.grid(row=6, column=1)

# Placing other entry fields
entry_disease.grid(row=7, column=1)
entry_mobile.grid(row=8, column=1)
entry_email.grid(row=9, column=1)

# Creating buttons for different actions
tk.Button(main_frame, text="Save", command=save_patient, width=12).grid(row=10, column=0, pady=10)
tk.Button(main_frame, text="Delete", command=delete_patient, width=12).grid(row=10, column=1)
tk.Button(main_frame, text="Modify", command=modify_patient, width=12).grid(row=11, column=0)
tk.Button(main_frame, text="Clear", command=clear_fields, width=12).grid(row=11, column=1)
tk.Button(main_frame, text="Exit App", command=exit_app, width=26).grid(row=12, column=0, columnspan=2, pady=10)

# Running the application loop
root.mainloop()
