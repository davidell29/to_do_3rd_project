import json

file_name = 'todo_list.json'


def load_tasks():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except:
        return {"tasks": []}


def save_tasks(tasks):
    try:
        with open(file_name, "w") as file:
            json.dump(tasks, file)
    except:
        print('Failed to save.')


def view_tasks():
    pass


def create_tasks():
    pass


def mark_tasks_comp():
    pass


def main():
    tasks = load_tasks()
    print(tasks)

    while True:
        print('\nTo-Do List Manager')
        print('1.View Tasks')
        print('2.Create Tasks')
        print('3.Complete Taks')
        print('4.Exit')

        choice = input('Enter your choice: ').strip()

        if choice == '1':
            view_tasks()
        elif choice == '2':
            create_tasks()
        elif choice == '3':
            mark_tasks_comp()
        elif choice == '4':
            print('Goodbye!')
            break
        else:
            print('Invalid choice. Try again.')


main()
