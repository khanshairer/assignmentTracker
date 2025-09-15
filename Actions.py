import Triage
import tkinter as tk
from tkinter import simpledialog, messagebox
from datetime import date
from datetime import datetime, date, timedelta
import os

"""
Description :@Custom_message give a universal design to all the pop up message box

"""


root = tk.Tk() 

def custom_message(title, message, color="blue"):
    """Creates a popup message box."""
    popup = tk.Toplevel(root)
    popup.title(title)
    popup.geometry("350x200")
    popup.config(bg="#2C3E50")

    # Title Label
    title_label = tk.Label(popup, text=title, font=("Arial", 14, "bold"), fg="white", bg="#34495E", pady=10)
    title_label.pack(fill="both")

    # Message Label
    msg_label = tk.Label(popup, text=message, font=("Arial", 12), fg="white", bg="#2C3E50", wraplength=300, pady=10)
    msg_label.pack()

    # Styled Button
    btn_ok = tk.Button(popup, text="OK", command=popup.destroy, bg=color, fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
    btn_ok.pack(pady=15)

    popup.transient(root)  # Keep on top of the main window
    popup.grab_set()  # Block interactions with main window


"""
Description : @create_triage_system Initialize the Priority Queue as an Assignment Triage System..

"""

def create_triage_system():
    global triage

    def yes():
        global triage
        triage = Triage.PQueue()
        with open("saved_triage.txt", "w") as file:
            file.write("0")
        custom_message("Success", "New Triage System Created!", color="green")  # Popup menu giving confirmation to the user
        popup.destroy() # close the pop up

    def no():
        popup.destroy()

    if triage is not None:
        popup = tk.Toplevel(root)
        popup.title("Create New Triage?")
        popup.geometry("350x180")
        popup.config(bg="#2C3E50")

        tk.Label(popup, text="You have already created a Triage System!\nDo you want to create a new one?",
                 font=("Arial", 11), fg="white", bg="#2C3E50", wraplength=320).pack(pady=10)

        btn_yes = tk.Button(popup, text="Yes", command=yes, bg="#27AE60", fg="white", font=("Arial", 11, "bold"))
        btn_yes.pack(pady=5)

        btn_no = tk.Button(popup, text="No", command=no, bg="#E74C3C", fg="white", font=("Arial", 11, "bold"))
        btn_no.pack(pady=5)

    else:
        triage = Triage.PQueue()
        with open("saved_triage.txt", "w") as file:
            file.write("0")
        custom_message("Success", "Triage System Created!", color="green")  # Give confirmation to the usser


"""
Description : @Add_Assignment Take requried input from the user to use the Priority Queue add Assignment function

"""

def Add_Assignment():
    global triage
    if triage is None:
        custom_message("Error", "Please create the Triage System first!", color="red")  # Handle Edge Caase when the triage System is not created
        return

    popup = tk.Toplevel(root)
    popup.title("Add Assignment")
    popup.geometry("350x300")
    popup.config(bg="#2C3E50")

    # Ask for required input for Adding Assignment to the system
    tk.Label(popup, text="Name:", fg="white", bg="#2C3E50", font=("Arial", 11)).pack()
    name_entry = tk.Entry(popup)
    name_entry.pack()

    tk.Label(popup, text="Due Date (yyyy-mm-dd):", fg="white", bg="#2C3E50", font=("Arial", 11)).pack()
    due_date_entry = tk.Entry(popup)  # take due date as an input from the users
    due_date_entry.pack()

    tk.Label(popup, text="Points:", fg="white", bg="#2C3E50", font=("Arial", 11)).pack()
    points_entry = tk.Entry(popup)
    points_entry.pack()

    # Submit function
    def submit_assignment():
        name = name_entry.get().strip()
        due_date_str = due_date_entry.get().strip()
        points = points_entry.get().strip()

        if not name or not due_date_str or not points:
            custom_message("Error", "All fields are required!", color="red")  # Show error message to the user if they leave any parameter empty while adding the assignment
            return

        try:
            #Convert `due_date`  string to a date object 
            due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            today = date.today()
            
            #Calculate `days_remaining' by subtracting todays date from due date.
            days_remaining = (due_date - today).days

            if days_remaining < 0:
                custom_message("Error", "The due date has already passed!", color="red")
                return
            
            points = int(points)  # Convert points to integer..since pop up takes input as string..

            triage.add_assignment(name, days_remaining, points)
            custom_message("Success", f"📌 {name} added!\nDue in {days_remaining} days.", color="green")  # Show confirmation To the users
            popup.destroy()
        except ValueError:
            custom_message("Error", "Invalid date or points format!", color="red")  # Show Error Message to the user when they type wrong points and  date formats

    btn_add = tk.Button(popup, text="Submit", command=submit_assignment, bg="blue", fg="white", font=("Arial", 12, "bold"))
    btn_add.pack(pady=10)


"""
Description : @Readd_Assignment Take necessary input for using priority queue readd Assignment function that 
update the existing assignment based on how many percentage it is done..

"""

def Readd_Assignment():
    global triage
    if triage is None:
        custom_message("Error", "Please create the Triage System first!", color="red")
        return

    popup = tk.Toplevel(root)
    popup.title("Readd Assignment")
    popup.geometry("350x350")
    popup.config(bg="#2C3E50")

    # Labels & Entries
    tk.Label(popup, text="Name:", fg="white", bg="#2C3E50").pack()
    name_entry = tk.Entry(popup)
    name_entry.pack()

    tk.Label(popup, text="Percentage Done (%):", fg="white", bg="#2C3E50").pack()
    percentage_entry = tk.Entry(popup)
    percentage_entry.pack()

    def submit_readd():
        name = name_entry.get()
        percentage_done = percentage_entry.get()

        if not name  or not percentage_done:
            custom_message("Error", "All fields are required!", color="red")
            return

        try:
            percentage_done = int(percentage_done)

            if not (0 <= percentage_done <= 100):
                custom_message("Error", "Percentage done must be between 0 and 100!", color="red")
                return

            triage.Readd_assignment(name,percentage_done)
            custom_message("Success", f"{name} has been updated in triage.", color="green")
            popup.destroy()
        except ValueError:
            custom_message("Error", "Days, Points, and Percentage must be numbers!", color="red")

    btn_readd = tk.Button(popup, text="Readd", command=submit_readd, bg="blue", fg="white", font=("Arial", 12, "bold"))
    btn_readd.pack(pady=10)


"""
Description : @Show_all Display the pop up message with all the assignment name in the triage system..

"""

def Show_All():
    global triage
    if triage is None:
        custom_message("Error", "Please create the Triage System first!", color="red")
        return

    popup = tk.Toplevel(root)
    popup.title("All Assignments")
    popup.geometry("400x400")
    popup.config(bg="#2C3E50")

    tk.Label(popup, text="Assignments", font=("Arial", 14, "bold"), fg="white", bg="#2C3E50").pack(pady=5)

    curr = triage.head
    if curr is None:
        tk.Label(popup, text="No assignments available!", fg="red", bg="#2C3E50").pack(pady=10)
    else:
        while curr:
            tk.Label(popup, text=f"{curr.name} - {curr.days_remaining} days left", fg="white", bg="#2C3E50").pack()
            curr = curr.next

    btn_close = tk.Button(popup, text="Close", command=popup.destroy, bg="red", fg="white", font=("Arial", 12, "bold"))
    btn_close.pack(pady=10)


"""
Description : @next_assignment Suggests user which assignment they should do next based on their priority

"""


def next_assignment():
    global triage
    if triage is None:
        custom_message("Error", "Please create the Triage System first!", color="red")
        return

    next_task = triage.NextAssignment()  # Call method to get the next assignment

    if next_task is None:
        custom_message("Next Assignment", "🎉 No pending assignments!", color="green")
        return

    # Fetch assignment details
    name = next_task
    curr = triage.head
    days_remaining = 0
    weight = 0

    while curr is not None:
        if curr.name == name:
            days_remaining = curr.days_remaining
            weight = curr.points
            break
        curr = curr.next

    # Create a popup window to show the user which assignment they should work on next
    popup = tk.Toplevel(root)
    popup.title("Next Assignment")
    popup.geometry("350x250")
    popup.config(bg="#2C3E50")

    # Title Label
    tk.Label(popup, text="📌 Next Assignment", font=("Arial", 14, "bold"), fg="white", bg="#34495E", pady=10).pack(fill="both")

    # Assignment Details
    tk.Label(popup, text=f"📖 Name: {name}", font=("Arial", 12), fg="white", bg="#2C3E50", pady=5).pack()
    tk.Label(popup, text=f"⏳ Days Remaining: {days_remaining}", font=("Arial", 12), fg="white", bg="#2C3E50", pady=5).pack()
    tk.Label(popup, text=f"⚖️ Weight: {weight} %", font=("Arial", 12), fg="white", bg="#2C3E50", pady=5).pack()

    # Close Button
    btn_close = tk.Button(popup, text="Close", command=popup.destroy, bg="red", fg="white", font=("Arial", 12, "bold"))
    btn_close.pack(pady=15)

    popup.transient(root)  # Keep on top of the main window
    popup.grab_set()  # Block interactions with the main window



"""
Description : @tasks_left tells user how many assignments they have left in the triage system.

"""

def tasks_left():
    """Show the number of tasks left in a popup"""
    global triage
    if triage is None:
        custom_message("Error", "Triage System is not created yet!", color="red")
        return

    task_count = triage.length  # Assuming `triage.length` holds the total number of tasks
    custom_message("Tasks Left", f"📋 Total Tasks Remaining: {task_count}", color="blue")


"""
Description : @mark_completed helps user to update the system when the assignment is completed.

"""

def mark_completed():
    """Remove a completed assignment"""
    global triage
    if triage is None:
        custom_message("Error", "Triage System is not created yet!", color="red")
        return

    # Create a pop-up window to show confirmation to users
    popup = tk.Toplevel(root)
    popup.title("Mark Assignment Completed")
    popup.geometry("350x200")
    popup.config(bg="#2C3E50")

    # Label & Entry
    tk.Label(popup, text="Enter Assignment Name to Complete:", fg="white", bg="#2C3E50", font=("Arial", 11)).pack(pady=5)
    name_entry = tk.Entry(popup, font=("Arial", 12))
    name_entry.pack(pady=5)

    def submit_completion():
        name = name_entry.get().strip()
        if not name:
            custom_message("Error", "Assignment name cannot be empty!", color="red")
            return
        
        # Try to finish the assignment
        if triage.Finish_assignment(name):
            custom_message("Success", f"✅ {name} marked as completed.", color="green")
            popup.destroy()
        else:
            custom_message("Error", f"⚠️ {name} not found in triage!", color="red")

    # Submit Button
    btn_submit = tk.Button(popup, text="Complete", command=submit_completion, bg="blue", fg="white", font=("Arial", 12, "bold"))
    btn_submit.pack(pady=10)

"""
Description : @save_and_quit save the assignments to saved_triage.txt and close the program..

"""

def save_and_quit():
    """Save all assignments to a text file and exit"""
    global triage
    if triage is None:
        messagebox.showwarning("Error", "Triage System is not created yet!")
        root.quit()
        return

    with open("saved_triage.txt", "w") as file:
        curr = triage.head
        file.write(f"{triage.length}\n")
        while curr:
            file.write(f"{curr.name}\n")
            file.write(f"{curr.add_date}\n")
            file.write(f"{curr.points}\n")
            file.write(f"{curr.days_remaining}\n")
            curr = curr.next

    messagebox.showinfo("Success", "Assignments saved successfully. Exiting...")
    root.quit()
    
"""
Description : @Check_warnings show user if any assingments has less than 3 days left for
submission

"""

def check_warnings():
    """Check for assignments due in less than 3 days and show a detailed popup warning."""
    global triage
    if triage is None:
        return  # No triage system, so do nothing

    warnings = []
    curr = triage.head

    # Collect assignments with less than 3 days remaining
    while curr:
        if curr.days_remaining < 3:
            warnings.append(curr.name)
        curr = curr.next

    # Match names and generate full warning details
    warning_messages = []
    curr = triage.head
    while curr:
        if curr.name in warnings:  # Match names found in warnings list
            warning_messages.append(f"📌 {curr.name}\nDays Left: {curr.days_remaining}\nWeight: {curr.points}")
        curr = curr.next

    # Show popup if there are any warnings
    if warning_messages:
        full_warning_message = "\n\n".join(warning_messages)  # Format messages
        custom_message("⚠️ Urgent Assignments!", full_warning_message, color="orange")

    # Schedule the function to run again in 10 minutes (600,000 ms)
    root.after(600000, check_warnings)


"""
Description : @Reload_Saved_Assignment reloads the saved assignments by the user

"""

def Reload_Saved_Assignment():
    global triage
    """Load saved assignments from 'saved_triage.txt' and restore them into the triage system."""
    if not os.path.exists("saved_triage.txt"):
        return  # If file doesn't exist, do nothing

    with open("saved_triage.txt", "r") as file:
        lines = file.readlines()

    if not lines:
        return  # Empty file, do nothing

    # Get the number of assignments from the first line
    try:
        num_entries = int(lines[0].strip())  # First line contains the count
    except ValueError:
        print("Error: Invalid format in saved_triage.txt!")
        return
    

    if num_entries == 0:
        return
    
    else:
        triage = Triage.PQueue()

    # Process assignments correctly
    for i in range(1, len(lines), 4):  # Now processing 4 lines per entry
        try:
            name = lines[i].strip()
            due_date = lines[i + 1].strip()  # Read the due date
            points = int(lines[i + 2].strip())
            days_remaining = int(lines[i+3].strip())
            # Convert stored due date to datetime and calculate days remaining
            due_date_obj = datetime.strptime(due_date, "%Y-%m-%d").date()
            days_remaining = days_remaining-(date.today()-due_date_obj).days  # Calculate actual days left

            # Add back to triage system
            triage.add_assignment(name, days_remaining, points)

        except (IndexError, ValueError) as e:
            print(f"Error processing assignment at line {i}: {e}")

"""
Description : @Check_Due_Date if any assignment has 0 days remaining for submission
then it asks customer if they did the assignment or not..

"""

def Check_Due_Date():
    """Check if any assignment has 0 days remaining and show individual popups."""
    global triage
    if triage is None or triage.head is None:
        return  # No assignments, nothing to check

    due_assignments = []
    curr = triage.head

    # Find assignments that have reached 0 days remaining
    while curr:
        if curr.days_remaining <= 0:  # Includes overdue tasks
            due_assignments.append(curr.name)
        curr = curr.next

    # If there are overdue assignments, process each one individually
    def show_due_popup(index):
        """Recursively show popups for each due assignment one by one."""
        if index >= len(due_assignments):
            return  # All popups have been displayed

        name = due_assignments[index]  # Get the current assignment name

        # Create a popup window
        popup = tk.Toplevel(root)
        popup.title(f"⚠️ {name} is Due Today!")
        popup.geometry("450x250")
        popup.config(bg="#2C3E50")

        # Center popup inside the main window
        root.update_idletasks()
        root_x = root.winfo_x()
        root_y = root.winfo_y()
        root_width = root.winfo_width()
        root_height = root.winfo_height()

        popup_x = root_x + (root_width // 2) - (450 // 2)
        popup_y = root_y + (root_height // 2) - (250 // 2)
        popup.geometry(f"450x250+{popup_x}+{popup_y}")

        # Title Label
        title_label = tk.Label(
            popup, text="⚠️ Assignment Due Today!",
            font=("Arial", 14, "bold"), fg="white", bg="#34495E", pady=10
        )
        title_label.pack(fill="both")

        # Assignment Name
        assignment_label = tk.Label(
            popup, text=f"📌 {name}", font=("Arial", 12, "bold"), fg="yellow",
            bg="#2C3E50", wraplength=420, pady=10
        )
        assignment_label.pack()

        # Button Frame for layout
        btn_frame = tk.Frame(popup, bg="#2C3E50")
        btn_frame.pack(pady=10)

        def mark_done():
            """Mark this assignment as completed and show the next popup."""
            triage.Finish_assignment(name)  # Remove from triage
            popup.destroy()
            custom_message("Success", f"✅ {name} marked as completed!", color="green")
            show_due_popup(index + 1)  # Show the next assignment popup

        def not_submitted():
            """Close the popup without marking assignments as done, move to the next one."""
            popup.destroy()
            custom_message("Reminder", f"⏳ {name} was not submitted!", color="orange")
            show_due_popup(index + 1)  # Show the next assignment popup

        #Done Button
        btn_done = tk.Button(
            btn_frame, text="✅ Done?", command=mark_done, 
            bg="#27AE60", fg="white", font=("Arial", 12, "bold"), width=15
        )
        btn_done.pack(side="left", padx=10)

        # Not Submitted Button
        btn_not_submitted = tk.Button(
            btn_frame, text="⏳ Not Submitted", command=not_submitted, 
            bg="#E74C3C", fg="white", font=("Arial", 12, "bold"), width=15
        )
        btn_not_submitted.pack(side="right", padx=10)

        popup.transient(root)  # Keep on top of the main window
        popup.grab_set()  # Block interactions with the main window

    # Start showing the first popup
    if due_assignments:
        show_due_popup(0)

    

