# 📝 Todo CLI App

A simple command-line Todo application written in Python that lets you manage your tasks interactively from the terminal.

## 📖 About

The app runs a persistent menu-driven loop where you can add, edit, delete, and toggle tasks — all from your terminal. Each todo is assigned a unique auto-incrementing ID, making it easy to reference and manage individual items.

## 🚀 How to Run

Make sure you have Python installed, then run:

```bash
python todo.py
```

## 🕹️ How to Use

Once launched, you'll be presented with a menu:

```
1. Add todo
2. Edit todo
3. Delete todo
4. Toggle completed
5. List all todos
6. Quit
```

Enter the number of the action you want to perform and follow the prompts.

## 📂 Features

- Add, edit, and delete todos
- Toggle todos between complete and incomplete
- Auto-incrementing unique IDs for each todo
- Timestamps on every todo item
- Input validation — handles non-numeric input without crashing
- Friendly feedback for every action (success, not found, empty input)

## 🛠️ Built With

- Python 3
- `datetime` (standard library)
