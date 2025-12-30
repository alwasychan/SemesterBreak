import json
import os
from datetime import datetime


class TodoApp:
    def __init__(self):
        self.filename = "todos.json"
        self.todos = self.load_todos()

    def load_todos(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r') as f:
                return json.load(f)
        return []

    def save_todos(self):
        with open(self.filename, 'w') as f:
            json.dump(self.todos, f, indent=2)

    def add_todo(self):
        task = input("Enter task: ")
        priority = input("Priority (high/medium/low): ").lower()

        todo = {
            'id': len(self.todos) + 1,
            'task': task,
            'priority': priority,
            'completed': False,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'completed_at': None
        }

        self.todos.append(todo)
        self.save_todos()
        print(f"✅ Added: {task}")

    def list_todos(self):
        if not self.todos:
            print("No todos yet!")
            return

        print("\n📝 Your Todos:")
        print("-" * 50)

        completed = [t for t in self.todos if t['completed']]
        pending = [t for t in self.todos if not t['completed']]

        if pending:
            print("\n⏳ PENDING:")
            for todo in pending:
                status = "✓" if todo['completed'] else " "
                print(f"{todo['id']}. [{status}] {todo['task']}")
                print(f"   Priority: {todo['priority']} | Created: {todo['created']}")

        if completed:
            print("\n✅ COMPLETED:")
            for todo in completed:
                print(f"{todo['id']}. [✓] {todo['task']}")
                print(f"   Completed: {todo['completed_at']}")

    def complete_todo(self):
        self.list_todos()
        try:
            todo_id = int(input("\nEnter todo ID to complete: "))
            for todo in self.todos:
                if todo['id'] == todo_id:
                    todo['completed'] = True
                    todo['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M")
                    self.save_todos()
                    print(f"✅ Completed: {todo['task']}")
                    return
            print("❌ Todo not found")
        except ValueError:
            print("❌ Invalid ID")

    def delete_todo(self):
        self.list_todos()
        try:
            todo_id = int(input("\nEnter todo ID to delete: "))
            self.todos = [t for t in self.todos if t['id'] != todo_id]
            self.save_todos()
            print("✅ Todo deleted")
        except ValueError:
            print("❌ Invalid ID")

    def run(self):
        while True:
            print("\n" + "=" * 30)
            print("📋 TODO LIST APP")
            print("=" * 30)
            print("1. Add todo")
            print("2. List todos")
            print("3. Complete todo")
            print("4. Delete todo")
            print("5. Exit")

            choice = input("\nChoice: ")

            if choice == "1":
                self.add_todo()
            elif choice == "2":
                self.list_todos()
            elif choice == "3":
                self.complete_todo()
            elif choice == "4":
                self.delete_todo()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("❌ Invalid choice")


if __name__ == "__main__":
    app = TodoApp()
    app.run()