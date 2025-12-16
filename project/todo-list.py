# Project: To-Do List Manager: to view, add, remove and exit

todo_list = []

def show_menu():
    print("\nTodo List App")
    print('1. Views Task')
    print('2. Add Task')
    print('3. Remove Task')
    print('4. Exit')

def view_task():
    if not todo_list:
        print('No task added')
    else:
        print('\nYour Tasks: ')
        for task_num, task in enumerate(todo_list, start=1):
            print(f'{task_num}.{task} ')

# add task
def add_task():
    task = input('Enter a new task: ')
    todo_list.append(task)
    print(f'{task} added succefully')


# remove task
def remove_task():
    # view_task()
    try:
        task_num = int(input('Enter the number of task you want to remove: '))
        removed = todo_list.pop(task_num -1)
        print(f'"{removed}" removed succufully') 
    except:
        print('Invalid task number.')


while True:
    show_menu()
    chioce = input('Choose an option: ')

    if chioce == '1':
        view_task()
    elif chioce == '2':
        add_task()
    elif chioce == '3':
        remove_task()
    elif chioce == '4':
        print('EXIT')
        break
    else:
        print('Invalid chioce. Re-try')




