# main.py

from menu import show_menu, get_user_choice
import task_manager

def main():
    while True:
        show_menu()
        choice = get_user_choice()

        if choice == '1':
            task_manager.view_tasks()
        elif choice == '2':
            task_manager.add_task()
        elif choice == '3':
            task_manager.remove_task()
        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose between 1 and 4.")

if __name__ == "__main__":
    main()
