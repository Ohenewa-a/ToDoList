class Node:
  def __init__(self, task, status="Pending"):
    self.task = task
    self.status = status
    self.next = None

class LinkedList:
  def __init__(self):
    self.head = None

  def append(self, task, status="Pending"):
    new_node = Node(task, status)
    if self.head is None:
      self.head = new_node
      return
    
    current_node = self.head
    while current_node.next:
      current_node = current_node.next
    current_node.next = new_node

  def display(self):
    elements = []
    current_node = self.head
    while current_node: 
      elements.append((current_node.task, current_node.status))
      current_node = current_node.next
    return elements
  
  def update_status(self, task, status):
    current_node = self.head
    while current_node:
      if current_node.task == task:
        current_node.status = status
        return
      current_node = current_node.next

  def delete(self, task):
    if self.head is None:
      return

    if self.head.task == task:
      self.head = self.head.next
      return

    current_node = self.head
    while current_node.next:
      if current_node.next.task == task:
        current_node.next = current_node.next.next
        return 
      current_node = current_node.next

class ToDoList:
  def __init__(self):
    self.tasks = LinkedList()

  def add_task(self, task):
    self.tasks.append(task)
    print(f"Task '{task}' added!")

  def view_tasks(self):
    tasks = self.tasks.display()
    for index, (task, status) in enumerate (tasks, start=1):
      print(f"{index}. {task} - {status}")

  def update_task_status(self, task, status):
    self.tasks.update_status(task, status)
    print(f"Task '{task}' status updated!")

  def delete_task(self, task):
    self.tasks.delete(task)
    print(f"Task '{task}' deleted!")

def main():
  todo_list = ToDoList()

  while True:
    print("\n1. Add Task")
    print("2. View Task")
    print("3. Update Task Status")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
      print()
      n_tasks = int(input("Number of tasks to be added: "))

      for i in range(n_tasks):
       task = input("Enter task name: ")
       todo_list.add_task(task)

    elif choice == "2":
      print("\nTasks: ")
      todo_list.view_tasks()

    elif choice == "3":
      task = input("Enter task: ")
      status = input("Enter new status: ")
      todo_list.update_task_status(task, status)

    elif choice == "4":
      task = input("Enter task name to delete: ")
      todo_list.delete_task(task)

    elif choice == "5":
      break

    else:
      print("Invalid choice. Please try again.")

if __name__ == "__main__":
  main()