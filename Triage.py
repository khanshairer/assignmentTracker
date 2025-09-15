from datetime import date
from datetime import datetime

class Node:
  def __init__(self, key,value):
    self.key = key
    self.value = value
    self.name = None
    self.days_remaining = None
    self.points = None
    self.add_date = None
    self.next = None
    self.prev = None
    
class PQueue:

  def __init__(self):

    self.head = None
    self.tail = None
    self.length = 0
    with open("triage.txt", "w") as file:
      file.write("")
    
  def add_assignment(self,name = None, days_remaining = None, points = None):
    name = str(name)
    days_remaining = int(days_remaining)
    points = int(points)

    key = days_remaining/points
    key = round(key, 2)
    Addition_date = str(date.today())

    # Open the file in append mode ('a') to write the assignment details
    with open("triage.txt", "a") as file:
        file.write(f"{name}\n")  # Writing data to file
        file.write(f"{days_remaining}\n")
        file.write(f"{points}\n")
        file.write(f"{Addition_date}\n")

    newNode = self.enqueue(key, name)
    newNode.name = name
    newNode.days_remaining = days_remaining
    newNode.points = points
    newNode.add_date = Addition_date
    self.length += 1

  def enqueue(self, key, value):
    new_node = Node(key, value)
    if self.head is None:
      self.head = new_node
      self.tail = new_node
    else:
      self.tail.next = new_node
      new_node.prev = self.tail
      self.tail = new_node

    return new_node

  def dequeue(self):
    if self.head is None:
      return None
    temp = self.head
    min = self.head.key
    min_node = self.head
    while temp is not None:
      if temp is None:
        continue
      if temp.key<min:
        min = temp.key
        min_node = temp
      temp = temp.next

    if min_node == self.head:
      self.head = self.head.next
      self.head.prev = None
      self.length -= 1
      return min_node.value

    if min_node == self.tail:
      self.tail = self.tail.prev
      self.tail.next = None
      self.length -= 1
      return min_node.value

    min_node.prev.next = min_node.next
    min_node.next.prev = min_node.prev
    self.length -= 1
    return min_node.value

  def NextAssignment(self):
    if self.head is None:
      return None
    temp = self.head
    min = self.head.key
    min_node = self.head
    while temp is not None:
      if temp is None:
        continue
      if temp.key<min:
        min = temp.key
        min_node = temp
      temp = temp.next


    return min_node.value



  def Readd_assignment(self,name,percentage_done):
    curr_assignment = self.head
    points = 0
    days_remaining = 0

    if percentage_done == 100:
      self.Finish_assignment(name)
      return

    while curr_assignment is not None:
        if curr_assignment.value == name:
          points = curr_assignment.points
          due_date_obj = datetime.strptime(curr_assignment.add_date, "%Y-%m-%d").date()
          days_remaining = curr_assignment.days_remaining-(date.today()-due_date_obj).days  # Calculate actual days left


        curr_assignment = curr_assignment.next

    days_remaining = int(days_remaining)
    points = int(points)
    percentage_done = int(percentage_done)
    updated_points = points - points*percentage_done/100
    key = days_remaining/updated_points
    self.Finish_assignment(name)

    self.add_assignment(name,days_remaining,updated_points)
    self.refresh_triage()


  def Finish_assignment(self, name):
    """Removes an assignment from the queue and refreshes the UI."""
    if self.head is None:
        return False  # No assignments to remove

    elif self.length == 1 and self.head.value == name:
        self.head = None
        self.tail = None
        self.length = 0
        return True

    curr_assignment = self.head

    while curr_assignment is not None:
        if curr_assignment.value == name:
            if curr_assignment == self.head:
                self.head = self.head.next
                if self.head:
                    self.head.prev = None
            elif curr_assignment == self.tail:
                self.tail = self.tail.prev
                self.tail.next = None
            else:
                curr_assignment.prev.next = curr_assignment.next
                curr_assignment.next.prev = curr_assignment.prev

            self.length -= 1
            return True  # Exit loop after removing
        curr_assignment = curr_assignment.next

    return False 

  def tasks_left(self):
    return self.length

  def print_queue(self):
    temp = self.head
    while temp is not None:
      print("Value: " +str(temp.value) + " " +"Key : "+ str(temp.key))
      temp = temp.next


  def refresh_triage(self):
    curr = self.head
    while(curr != None):
      with open("triage.txt", "a") as file:
        file.write(f"{curr.name}\n")  # Writing data to file
        file.write(f"{curr.days_remaining}\n")
        file.write(f"{curr.points}\n")
        file.write(f"{curr.add_date}\n")

      curr = curr.next

  
  def show_warnings(self):
    curr = self.head
    while(curr != None):
      if(curr.days_remaining <= 3):
        print(f"{curr.name} is due in {curr.days_remaining}")
      curr = curr.next

  def clear(self):
    with open("triage.txt", "w") as file:
      file.write("")

    curr = self.head
    while(curr != None):
      curr.key = None
      curr.value = None
      curr.name = None
      curr.days_remaining = None
      curr.points = None
      curr.add_date = None
      curr.next = None
      curr.prev = None
      curr = curr.next
    
        

    