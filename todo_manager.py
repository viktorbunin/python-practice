tasks = ["Meet Neil", "Do Coding Temple assignments", "Go to the gym"]

print("========================================")
print("             My To-Do List")
print("========================================")

for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task}")

print(f"\nTotal tasks: {len(tasks)}")

# I'm not quite doing the right data validation here. I'm only checking if it's a number, not if it's a valid choice (1 or 2). But this is a good start for now.
try:
    choice = int(input("\nWhat would you like to do?\n1. Add a task\n2. Remove a task\n\nChoice: "))
except ValueError:
    print("Invalid choice. Defaulting to 1 (Add a task).")
    choice = 1

if choice == 1:
    new_task = input("Enter new task: ")
    tasks.append(new_task)
elif choice == 2:
    try:
        remove_task = int(input("Enter the task number to remove: "))
        tasks.pop(remove_task - 1) # a human will say task 3, but the list index is 2, so we subtract 1
    except (ValueError, IndexError):
        print("Invalid task number. Defaulting to removing the most recent task.")
        tasks.pop()
        # I don't quite love this either. Really I should just re-prompt the user until they give a valid task number, but this is a good start for now.
else: 
    print("Invalid choice. Please enter 1 or 2.")
    # I should exit from here, but also my validation should have made sure I never got to this point in the first place. It's fine, I'm just focused on working with lists for now.

print("\nUpdated list:")
for i, task in enumerate(tasks, start=1):
    print(f"{i}. {task}")
print(f"\nTotal tasks: {len(tasks)}")