tasks = []

try:
    with open('filename.txt', 'r') as f:
        tasks = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    tasks = []


while True:
    print('\n1. Add Task\n')
    print('2. Show Tasks\n')
    print('3. Exit & Save\n')
    choice = input('Please choose your option: ')

    if choice == '1':
        item = input('Write down your task: ')
        tasks.append(item)
    elif choice == '2':
        for index, task in enumerate(tasks, start=1):
            print(f'{index}. {task}')
    elif choice == '3':
        task_string = '\n'.join(tasks)
        with open('filename.txt', 'w') as f:
            f.write(task_string)
        print("All good. Bye! Bye!")
        break
    else:
        print('Invalid choice, try again.')


