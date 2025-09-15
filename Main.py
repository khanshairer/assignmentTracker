"""

Description :  This Main.py simulates a graphical user interface(GUI) that will allow customer
to create a to-do list for assignments where they can add assignments, get recommendations what
to do next, save and exit. Moreoer, whenever they reopen the program it will reload the saved
system. The program will show warnings when any assignments due data is less than 2..Also , ask
for if user did the due assignment or not....

Version : 1.0.1
Author : Sharier Khan


"""

import Triage
import Actions
import tkinter as tk
from datetime import date
from datetime import datetime, date, timedelta
from Actions import root
import os


# Check if file exists before reading
triage = None


# Set up the main program window
root.geometry("600x700")
root.title("Triage System")
root.config(bg="#2C3E50")  # set up Dark background

# Frame to hold buttons that will help to edit,position the button better
frame = tk.Frame(root, bg="#2C3E50")
frame.pack(expand=True)

# Uniform Style for buttons
button_style = {
    "width": 20, 
    "height": 2, 
    "font": ("Arial", 12, "bold"),
    "borderwidth": 3
}

# All the Buttons for full program with grid layout
btn_start = tk.Button(frame, text="Create Triage", command=Actions.create_triage_system, bg="#27AE60", fg="white", **button_style)
btn_stop = tk.Button(frame, text="Add Assignment", command=Actions.Add_Assignment, bg="#E74C3C", fg="white", **button_style)
btn_readd = tk.Button(frame, text="Readd Assignment", command=Actions.Readd_Assignment, bg="#F39C12", fg="white", **button_style)
btn_nextAssignment = tk.Button(frame, text="Next Assignment", command=Actions.next_assignment, bg="#8E44AD", fg="white", **button_style)
btn_showAll = tk.Button(frame, text="Show All", command=Actions.Show_All, bg="#3498DB", fg="white", **button_style)
btn_tasksLeft = tk.Button(frame, text="Tasks Left", command=Actions.tasks_left, bg="#16A085", fg="white", **button_style)
btn_markCompleted = tk.Button(frame, text="Mark Completed", command=Actions.mark_completed, bg="#C0392B", fg="white", **button_style)
btn_saveQuit = tk.Button(frame, text="Save & Quit", command=Actions.save_and_quit, bg="#34495E", fg="white", **button_style)

# Setting up Positioning in grid
btn_start.grid(row=0, column=0, padx=10, pady=10)
btn_stop.grid(row=1, column=0, padx=10, pady=10)
btn_nextAssignment.grid(row=2, column=0, padx=10, pady=10)
btn_readd.grid(row=3, column=0, padx=10, pady=10)
btn_showAll.grid(row=4, column=0, padx=10, pady=10)
btn_tasksLeft.grid(row=5, column=0, padx=10, pady=10)
btn_markCompleted.grid(row=6, column=0, padx=10, pady=10)
btn_saveQuit.grid(row=7, column=0, padx=10, pady=10)

# When ever we load the prgram it will alwyas check if user saved any previous triage system
Actions.Reload_Saved_Assignment()
# check immmediately if any assignment pass the due date
Actions.Check_Due_Date()    

# After few minutes it will keep checking if any assingment is going to be over due in 2 days o=or less
root.after(300000, Actions.check_warnings) 

# After few minutes it will keep checking if any assignmet passed the due date
root.after(200000, Actions.Check_Due_Date)  


root.mainloop()