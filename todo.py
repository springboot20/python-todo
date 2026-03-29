from datetime import datetime

class Todo:
    def __init__(self):
        self.todos = []
        self._counter = 1

    def add_todo(self, todo: str):
        new_todo = {
            "id": self._counter,
            "todo": todo,
            "is_completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        self.todos.append(new_todo)
        self._counter += 1
        print(f"✅ Todo #{new_todo['id']} added")

    def edit_todo(self, id: int, new_todo: str):
        for todo in self.todos:
            if todo["id"] == id:
                todo["todo"] = new_todo
                print(f"✏️  Todo #{id} updated")
                return
            
        print(f"⚠️ No todo found with ID {id}")

    def toggle_completed(self, id: int):
        for todo in self.todos:
            if todo["id"] == id:
                todo["is_completed"] = not(todo["is_completed"])
                status = "completed" if todo["is_completed"] else "incomplete"
                print(f"🔄 Todo #{id} marked as {status}")
                return
        
        print(f"⚠️ No todo found with ID {id}")

    def delete_todo(self, id: int):
        for index,todo in enumerate(self.todos):
            if todo["id"] == id:
                self.todos.pop(index)
                print(f"🗑️ Todo #{id} deleted")
                return

        print(f"⚠️ No todo found with ID {id}")

    def display_todos(self):
        if not self.todos:
            print("\n No todos yet.")
            return
        print("\n Your todos")
        print("-" * 40)
        
        for todo in self.todos:
            status = "✅" if todo["is_completed"] else "⬜"
            print(f" [{todo['id']}] {status} {todo['todo']} ({todo['created_at']})")
        print("-" * 40)


def menu():
    print("""
  ┌─────────────────────────┐
  │      📝 Todo App        │
  ├─────────────────────────┤
  │  1. Add todo            │
  │  2. Edit todo           │
  │  3. Delete todo         │
  │  4. Toggle completed    │
  │  5. List all todos      │
  │  6. Quit                │
  └─────────────────────────┘""")


def get_option() -> int:
    """Prompt for a menu option, re-prompting on invalid input."""
    while True:
        try:
            return int(input("choose an option form the menu to continue!!: "))
        except ValueError:
            print(f"⚠️ Please Enter a number")

def get_id(prompt: str)-> int:
    """Prompt for a todo ID, re-prompting on invalid input."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print(f"⚠️ Please Enter a valid ID")


def main():  
    todos = Todo()
    menu()

    while True:
        option = get_option();

        if option == 1:
            todo_item = input("\nEnter a todo: ").strip()
            if todo_item :
                todos.add_todo(todo_item)
            else:
                print(f"⚠️ Todo cannot be empty")

        elif option == 2:
            todo_id = get_id("\nEnter the todo ID to edit: ")
            new_item = input("Enter a new todo: ").strip()

            if new_item:
                todos.edit_todo(todo_id, new_item)
            else:
                print(f"⚠️ Todo cannot be empty")

        elif option == 3:
            todo_id = get_id("\nEnter the todo ID to delete: ")
            todos.delete_todo(todo_id)

        elif option == 4:
            todo_id = get_id("\nEnter the todo ID to toggle: ")
            todos.toggle_completed(todo_id)

        elif option == 5:
            todos.display_todos()

        elif option == 6:
            print("👋 Goodbye!")
            break

        else:
            print("⚠️ Invalid option. Choose between 1 and 6.")


if __name__ == "__main__":
    main()

