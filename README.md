# 📝 Assignment Triage System

The **Assignment Triage System** is a **Python application** built with **tkinter** that helps users **manage and prioritize assignments** efficiently.  
It uses a **Priority Queue data structure** to determine which task should be completed first based on urgency and importance, creating a guided workflow for academic or project-based tasks.

---

## 🌐 Live Demo Video
🎥 [Watch the Demo](https://www.youtube.com/watch?v=VRu0jfFjJSk)

---

## ✨ Features
- 🗂 **Create Assignment Triage System**  
  Add assignments with priority levels (e.g., deadlines, difficulty, importance).  

- ➕ **Partially Add Assignments**  
  Add tasks incrementally — perfect for brainstorming as you go.  

- 📊 **Priority-Based Guidance**  
  The system dynamically **guides you on which task to complete next**, based on priority queue logic.  

- 🔄 **Re-add Assignments**  
  Modify and re-add incomplete or partially added tasks.

- ✅ **Mark as Finished**  
  Mark assignments as **completed**, automatically updating the priority list.  

- 💾 **Save & Load Progress**  
  - Save your current state to continue later.  
  - Restart the session whenever needed.

- 🖥 **Interactive Pygame Interface**  
  - Visual and interactive UI built with **Pygame**.  
  - Clickable buttons and smooth task navigation.

---

## 🖼️ Screenshot

Here’s how the system looks in action:  

![Triage System Screenshot](assets/triage_system_ui.png)  
*Main menu showing different task management options.*

> Buttons include:  
> - **Create Triage**, **Add Assignment**, **Next Assignment**,  
> - **Re-add Assignment**, **Show All**, **Tasks Left**, **Mark Completed**, **Save & Quit**.

---

## ⚙️ Tech Stack
- **Language:** Python (3.8 or higher)  
- **Graphics & UI:** tkinter  
- **Core Data Structure:** Priority Queue (Min-Heap)  
- **Storage:** Local file-based save/load system (JSON or text files)
---


---

## 🚀 How It Works
1. **Start the System:** Launch the application to access the triage interface.  
2. **Add Assignments:**  
   - Enter assignment name, description, and priority score.  
   - You can add tasks partially and continue later.
3. **Guided Workflow:**  
   - The system uses **Priority Queue** logic to suggest **which task to work on next**.  
   - Highest priority tasks always appear at the top.
4. **Finish Tasks:**  
   - Mark assignments as finished to clear them from the queue.
5. **Save Progress:**  
   - Save your session to return later.  
   - Restart for a fresh queue whenever needed.

---

## 🏗️ Getting Started

### **Prerequisites**
- Python 3.8 or later  
- tkinter installed

Install tkinter:
```bash
pip install tkinter


## 📂 Project Structure
