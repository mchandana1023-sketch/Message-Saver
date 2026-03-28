import tkinter as tk
from tkinter import messagebox

# -------------------- Main Window --------------------
root = tk.Tk()
root.title("Message Saver App")
root.geometry("400x400")
root.resizable(False, False)

messages = []

# -------------------- Functions --------------------
def add_message():
    """Add message from entry to the listbox"""
    msg = entry.get().strip()
    if msg:
        messages.append(msg)
        update_messages()
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Message cannot be empty!")

def delete_message():
    """Delete the selected message"""
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        messages.pop(index)
        update_messages()
    else:
        messagebox.showwarning("Warning", "Select a message to delete!")

def update_messages():
    """Refresh the listbox with current messages"""
    listbox.delete(0, tk.END)
    for i, msg in enumerate(messages, start=1):
        listbox.insert(tk.END, f"{i}. {msg}")

# -------------------- Widgets --------------------
# Input field
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

# Buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=5)

add_btn = tk.Button(frame_buttons, text="Add Message", command=add_message, width=15, bg="#4CAF50", fg="white")
add_btn.pack(side=tk.LEFT, padx=5)

delete_btn = tk.Button(frame_buttons, text="Delete Selected", command=delete_message, width=15, bg="#f44336", fg="white")
delete_btn.pack(side=tk.LEFT, padx=5)

# Listbox to display messages
listbox = tk.Listbox(root, width=50, height=15, font=("Arial", 12))
listbox.pack(pady=10)

# Run the GUI
root.mainloop()
