#task 1 (to do list using python)
import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("500x600")
root.resizable(False, False)

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task")

def update_task():
    try:
        index = listbox.curselection()[0]
        new_task = task_entry.get()
        if new_task:
            tasks[index] = new_task
            listbox.delete(index)
            listbox.insert(index, new_task)
            task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Enter new task name")
    except:
        messagebox.showwarning("Warning", "Select a task to update")

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
    except:
        messagebox.showwarning("Warning", "Select a task to delete")

def mark_completed():
    try:
        index = listbox.curselection()[0]
        task = listbox.get(index)
        listbox.delete(index)
        listbox.insert(index, task + " ✔")
    except:
        messagebox.showwarning("Warning", "Select a task to mark complete")

# UI Components
title = tk.Label(root, text="To-Do List", font=("Arial", 20, "bold"))
title.pack(pady=10)

task_entry = tk.Entry(root, width=35, font=("Arial", 14))
task_entry.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add Task", width=12, command=add_task).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update Task", width=12, command=update_task).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Delete Task", width=12, command=delete_task).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Complete Task", width=12, command=mark_completed).grid(row=1, column=1, padx=5, pady=5)

listbox = tk.Listbox(root, width=45, height=12, font=("Arial", 11))
listbox.pack(pady=10)

root.mainloop()


