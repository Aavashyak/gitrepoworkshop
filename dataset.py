import os
import tkinter as tk
import pandas as pd

# Define paths to check
documents_path = "/home/aavashyak/Documents/a.ods"
local_path = "a.ods"

# Select the path that actually exists
if os.path.exists(documents_path):
    file_to_open = documents_path
else:
    file_to_open = local_path

# Load the ODS file
df = pd.read_excel(file_to_open, engine="odf")
students = dict(zip(df["name"].str.lower(), df["age"]))

def search():
    text = entry.get().lower()
    for name in students:
        if name in text:
            result.config(text=f"{name.title()}'s age is {students[name]}")
            return
    result.config(text="Student not found")

# GUI Setup
root = tk.Tk()
root.title("Student Chatbot")
root.geometry("400x200")

tk.Label(root, text="Ask a question").pack(pady=5)

entry = tk.Entry(root, width=40)
entry.pack(pady=5)

tk.Button(root, text="Search", command=search).pack(pady=5)

result = tk.Label(root, text="", font=("Liberation Sans", 12))
result.pack(pady=10)

root.mainloop()

