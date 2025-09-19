import tkinter as tk
from tkinter import messagebox

# A dictionary to store contacts. The key is the name, and the value is a dictionary
# containing phone, email, and address.
contacts = {}

def add_update_contact():
    """Adds a new contact or updates an existing one."""
    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()
    address = address_entry.get().strip()

    if not name or not phone:
        messagebox.showerror("Error", "Name and Phone are required fields.")
        return

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    messagebox.showinfo("Success", f"Contact '{name}' has been saved.")
    clear_entries()
    view_contacts()

def view_contacts():
    """Displays all contacts in the listbox."""
    contact_listbox.delete(0, tk.END)
    if not contacts:
        contact_listbox.insert(tk.END, "No contacts found.")
        return

    for name in sorted(contacts.keys()):
        phone = contacts[name]["phone"]
        contact_listbox.insert(tk.END, f"{name} - {phone}")

def search_contact():
    """Searches for a contact by name or phone number and displays the result."""
    query = search_entry.get().strip().lower()
    
    # Clear previous search results
    contact_listbox.delete(0, tk.END)

    if not query:
        messagebox.showwarning("Warning", "Please enter a search query.")
        view_contacts()
        return

    found = False
    for name, details in contacts.items():
        if query in name.lower() or query in details['phone'].lower():
            contact_listbox.insert(tk.END, f"{name} - {details['phone']}")
            found = True
    
    if not found:
        contact_listbox.insert(tk.END, "No matching contacts found.")

def load_selected_contact():
    """Loads details of the selected contact into the entry fields."""
    try:
        selected_index = contact_listbox.curselection()[0]
        selected_text = contact_listbox.get(selected_index)
        name = selected_text.split(' - ')[0]
        
        details = contacts.get(name)
        if details:
            clear_entries()
            name_entry.insert(0, name)
            phone_entry.insert(0, details["phone"])
            email_entry.insert(0, details["email"])
            address_entry.insert(0, details["address"])

    except IndexError:
        messagebox.showwarning("Warning", "Please select a contact to view/update.")

def delete_contact():
    """Deletes the selected contact from the contact book."""
    try:
        selected_index = contact_listbox.curselection()[0]
        selected_text = contact_listbox.get(selected_index)
        name = selected_text.split(' - ')[0]
        
        if messagebox.askyesno("Delete Contact", f"Are you sure you want to delete '{name}'?"):
            del contacts[name]
            messagebox.showinfo("Success", f"Contact '{name}' has been deleted.")
            clear_entries()
            view_contacts()

    except IndexError:
        messagebox.showwarning("Warning", "Please select a contact to delete.")

def clear_entries():
    """Clears all input entry fields."""
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)

# --- GUI Setup ---
root = tk.Tk()
root.title("Contact Book")
root.geometry("600x650")
root.resizable(False, False)

# Main frame for the application
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill=tk.BOTH, expand=True)

# Frame for adding/updating contacts
add_frame = tk.LabelFrame(main_frame, text="Add/Update Contact", padx=10, pady=10)
add_frame.pack(pady=10, fill=tk.X)

tk.Label(add_frame, text="Name:").grid(row=0, column=0, sticky="w", pady=2)
name_entry = tk.Entry(add_frame, width=40)
name_entry.grid(row=0, column=1, pady=2, padx=5)

tk.Label(add_frame, text="Phone:").grid(row=1, column=0, sticky="w", pady=2)
phone_entry = tk.Entry(add_frame, width=40)
phone_entry.grid(row=1, column=1, pady=2, padx=5)

tk.Label(add_frame, text="Email:").grid(row=2, column=0, sticky="w", pady=2)
email_entry = tk.Entry(add_frame, width=40)
email_entry.grid(row=2, column=1, pady=2, padx=5)

tk.Label(add_frame, text="Address:").grid(row=3, column=0, sticky="w", pady=2)
address_entry = tk.Entry(add_frame, width=40)
address_entry.grid(row=3, column=1, pady=2, padx=5)

add_button = tk.Button(add_frame, text="Save Contact", command=add_update_contact)
add_button.grid(row=4, column=1, pady=10)

# Frame for viewing and searching contacts
view_frame = tk.LabelFrame(main_frame, text="Contacts", padx=10, pady=10)
view_frame.pack(pady=10, fill=tk.BOTH, expand=True)

search_frame = tk.Frame(view_frame)
search_frame.pack(pady=5, fill=tk.X)

search_label = tk.Label(search_frame, text="Search:")
search_label.pack(side=tk.LEFT, padx=(0, 5))

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

search_button = tk.Button(search_frame, text="Search", command=search_contact)
search_button.pack(side=tk.LEFT, padx=5)

contact_listbox = tk.Listbox(view_frame, height=15)
contact_listbox.pack(fill=tk.BOTH, expand=True)

# Scrollbar for the listbox
scrollbar = tk.Scrollbar(view_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
contact_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=contact_listbox.yview)

# Frame for action buttons
action_frame = tk.Frame(view_frame, pady=5)
action_frame.pack(fill=tk.X)

load_button = tk.Button(action_frame, text="View/Update", command=load_selected_contact)
load_button.pack(side=tk.LEFT, expand=True, padx=5)

delete_button = tk.Button(action_frame, text="Delete", command=delete_contact)
delete_button.pack(side=tk.LEFT, expand=True, padx=5)

view_all_button = tk.Button(action_frame, text="View All", command=view_contacts)
view_all_button.pack(side=tk.LEFT, expand=True, padx=5)

# Initialize the contact list display
view_contacts()

# Start the main event loop
root.mainloop()
