task_list = ["Take out the trash", "Mow the lawn", "Feed the dog"]
print("="*30)
print(f"My To-Do List".center(30))
print("="*30)
for i, task in enumerate(task_list, start=1):
    print(f"{i}. {task}")
print(f"\nTotal tasks: {len(task_list)}")

print(f"\nWhat would you like to do?")
#Option list
option_list = ["Add a task", "Remove a task"]
for i, option in enumerate(option_list, start=1):
    print(f"{i}. {option}")
#choice section
#had to work on this for an hour then realized i couldn't do it based off the unhelpful guided example and lessons in this course so i went to the internet to learn how to make a numbered list with the list I already created. PLEASE REACH OUT TO ME ON THIS!! too often now am i having to find solutions on the internet instead of daily lessons here in this course online. very frustrating. not even a video for this module.
choice= input("\nChoice: ")
if choice =="1":
    new_task = input("Enter new task: ")
    task_list.append(new_task)
elif choice =="2":
    try:
        task_num =int(input("Enter task number to remove: "))
        if task_num<1:
            print("Invalid task number.")
            task_list.pop(task_num - 1)
    except (ValueError, IndexError):
        print("Invalid task number.")
    
else:
    print("Invalid entry.")

print("Updated List: ")

for i, task in enumerate(task_list, start=1):
    print(f"{i}. {task}")
print(f"\nTotal Tasks: {len(task_list)}")